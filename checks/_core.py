"""Runner for the self-check cells of the course notebooks.

Each notebook calls ``check.pN(globals())`` after a step. The checks read the
student's variables from that namespace, so they work the same in Codespaces,
Colab and a local Jupyter, without reading the notebook file.

© 2026 Andrés Leiva-Araos. Código bajo licencia MIT (ver LICENSE-CODE).
"""


import contextlib
import io
import json
import re
import urllib.error
import urllib.request

API = "https://api.github.com"
COURSE_REPO = "Puertarra/udd-curso-abierto-python-github"
_CACHE = {}


class Missing(Exception):
    """A required variable is not defined or still holds the placeholder ``...``."""


def need(ns, name, kind=None):
    """Return ``ns[name]``; raise Missing if absent or still ``...``.

    If ``kind`` is given, the value must be an instance of it.
    """
    if name not in ns or ns[name] is Ellipsis:
        raise Missing(name)
    value = ns[name]
    if kind is not None:
        kinds = kind if isinstance(kind, tuple) else (kind,)
        # bool is a subclass of int, but True is never a valid amount
        if not isinstance(value, kinds) or (isinstance(value, bool) and bool not in kinds):
            names = " o ".join(k.__name__ for k in kinds)
            raise AssertionError(f"`{name}` debería ser de tipo {names}, pero es {type(value).__name__}")
    return value


def clp(amount):
    """Chilean peso format: 551168 -> '$551.168'."""
    return "$" + f"{amount:,}".replace(",", ".")


def gh_get(path):
    """GET a path of the GitHub REST API (public data, no token). Returns JSON, or None on 404."""
    if path in _CACHE:
        return _CACHE[path]
    request = urllib.request.Request(API + path, headers={
        "Accept": "application/vnd.github+json", "User-Agent": "curso-abierto-python-github"})
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            data = json.load(response)
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            data = None
        elif exc.code in (403, 429):
            raise AssertionError("GitHub limitó las consultas sin cuenta (unas 60 por hora): espera unos minutos y repite")
        else:
            raise AssertionError(f"GitHub respondió con el código {exc.code}")
    except urllib.error.URLError as exc:
        raise AssertionError(f"no pude conectarme a GitHub ({exc.reason}): revisa tu conexión")
    _CACHE[path] = data
    return data


def rerun(ns, marker, overrides):
    """Run the student's cell again with other input data and return its namespace.

    The cell is the last input in the IPython history that starts with ``marker`` (its first
    comment line). Each name in ``overrides`` must be assigned on one line in that cell; that
    line is replaced by the new value. Output is silenced.
    """
    history = ns.get("In") or ns.get("_ih") or []
    source = next((s for s in reversed(history) if s.lstrip().startswith(marker)), None)
    if source is None:
        raise AssertionError(f"no encuentro tu celda: debe seguir empezando con `{marker}` y debes haberla ejecutado")
    for name, value in overrides.items():
        pattern = rf"^{re.escape(name)}\s*=.*$"
        if not re.search(pattern, source, flags=re.M):
            raise AssertionError(f"no encuentro la línea `{name} = ...` con los datos del enunciado")
        source = re.sub(pattern, lambda _m, n=name, v=value: f"{n} = {v!r}", source, count=1, flags=re.M)
    scope = {"DATA": ns["DATA"]} if "DATA" in ns else {}  # fresh scope: no stale results from the first run
    with contextlib.redirect_stdout(io.StringIO()):
        exec(source, scope)  # noqa: S102  (the student's own code, in his own kernel)
    return scope


TESTS_MARKER = "# P3 · Tus pruebas"


def own_tests(ns, minimum=2):
    """The student's own test cell for P3: at least ``minimum`` asserts, and all of them pass now.

    The cell is the last input in the IPython history that starts with ``TESTS_MARKER``.
    """
    history = ns.get("In") or ns.get("_ih") or []
    source = next((s for s in reversed(history) if s.lstrip().startswith(TESTS_MARKER)), None)
    if source is None:
        raise AssertionError(f"no encuentro tu celda de pruebas: debe empezar con `{TESTS_MARKER}` y debes haberla ejecutado")
    count = sum(line.strip().startswith("assert ") for line in source.splitlines())
    assert count >= minimum, f"tu celda de pruebas tiene {count} `assert` y debe tener al menos {minimum}"
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(source, dict(ns))  # noqa: S102  (the student's own tests, in his own kernel)
    except AssertionError as exc:
        detail = f": {exc}" if str(exc) else ""
        raise AssertionError(f"una de tus pruebas falla{detail}; revisa tu código o el valor que esperabas")


def run(label, checks, ns, notes=None):
    """Run ``checks`` (list of (description, function(ns))) and print a report in Spanish."""
    _CACHE.clear()
    results = []
    missing = set()
    for description, fn in checks:
        try:
            fn(ns)
            results.append((True, description, ""))
        except Missing as exc:
            missing.add(str(exc))
            results.append((False, description, f"falta definir `{exc}` o todavía vale `...`"))
        except AssertionError as exc:
            results.append((False, description, str(exc) or "el resultado no es el esperado"))
        except Exception as exc:  # the student's values may break a check in any way
            results.append((False, description, f"{type(exc).__name__}: {exc}"))

    passed = sum(ok for ok, _, _ in results)
    total = len(results)
    if passed == 0 and missing and all(not ok for ok, _, _ in results):
        print(f"{label}: todavía no lo intentas (faltan {', '.join(f'`{m}`' for m in sorted(missing))}).")
        return
    print(f"{label}: {passed} de {total} pruebas aprobadas\n")
    for ok, description, message in results:
        print(f"  {'✅' if ok else '❌'} {description}")
        if not ok:
            print(f"      → {message}")
    for note in notes or []:
        print(f"\n  ℹ️  {note}")
    if passed == total:
        step = label.split(" ·")[0]
        after = "Terminaste el recorrido; P4 es opcional." if step == "P3" else "Puedes pasar al siguiente peldaño."
        print(f"\n☑ {step} completado. {after}")
    else:
        print("\nRevisa lo marcado con ❌, corrige tu código, vuelve a ejecutar su celda y luego esta.")
