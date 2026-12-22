"""Self-checks for notebook 02 · GitHub I: tu repositorio.

They read the student's public repository through the GitHub API, so they need internet.

© 2026 Andrés Leiva-Araos. Código bajo licencia MIT (ver LICENSE-CODE).
"""
from checks import _github as gh
from checks._core import need, run


def _where(ns):
    return need(ns, "github_user", str).strip(), need(ns, "repo_name", str).strip()


# ---------------------------------------------------------------- P0
def p0(ns):
    def user(ns):
        need(ns, "github_user", str)

    def public_repo(ns):
        data = gh.repo(*_where(ns))
        assert not data.get("private"), "el repositorio es privado: cámbialo a público en Settings"

    def two_commits(ns):
        count = len(gh.commits(*_where(ns)))
        assert count >= 2, f"tu repositorio tiene {count} commit(s) en GitHub; ¿hiciste `git push`?"

    def prediction(ns):
        need(ns, "my_prediction", int)

    notes = []
    try:
        if isinstance(ns.get("my_prediction"), int):
            actual = len(gh.commits(*_where(ns)))
            notes.append(f"Predijiste {ns['my_prediction']} commits y GitHub tiene {actual}: el primero lo creó GitHub "
                         "con el README y el segundo es el tuyo.")
    except Exception:  # the report above already explains connection problems
        pass
    run("P0 · Ejecutar", [
        ("Escribiste tu usuario de GitHub", user),
        ("`mi-primer-repo` existe en GitHub y es público", public_repo),
        ("Tu commit llegó a GitHub (al menos 2 commits)", two_commits),
        ("Registraste tu predicción", prediction),
    ], ns, notes)


# ---------------------------------------------------------------- P1
def p1(ns):
    def commands(ns):
        gh.filled(ns, "commands_p1", ["git clone", "git add", "git commit", "git push", "git pull"])

    def notes_file(ns):
        content = gh.text(*_where(ns), "notas.md")
        assert content is not None, "no encuentro `notas.md` en GitHub: ¿hiciste push desde copia-2?"
        lines = [line for line in content.splitlines() if line.strip()]
        assert len(lines) >= 3, f"`notas.md` tiene {len(lines)} línea(s) con texto y debe tener al menos 3"

    def docs_commit(ns):
        messages = [gh.message(c) for c in gh.commits(*_where(ns))]
        assert any(m.startswith("docs:") and "nota" in m.lower() for m in messages), \
            "no encuentro el commit `docs: ...` que agrega las notas"

    run("P1 · Completar", [
        ("Tus comandos están completos", commands),
        ("`notas.md` está en GitHub con al menos tres líneas", notes_file),
        ("Hay un commit `docs:` que agrega las notas", docs_commit),
    ], ns)


# ---------------------------------------------------------------- P2
def p2(ns):
    def commands(ns):
        gh.filled(ns, "commands_p2", ["git pull", "git add", "git commit", "git push"])

    def merge_commit(ns):
        merges = [c for c in gh.commits(*_where(ns)) if len(c.get("parents", [])) == 2]
        assert merges, "no encuentro un commit con dos padres: ¿cerraste el merge con `git commit` y lo publicaste?"

    def no_markers(ns):
        content = gh.text(*_where(ns), "notas.md") or ""
        markers = [m for m in ("<<<<<<<", "=======", ">>>>>>>") if m in content]
        assert not markers, f"`notas.md` todavía tiene marcas de conflicto: {', '.join(markers)}"

    run("P2 · Modificar", [
        ("Anotaste los comandos de la resolución", commands),
        ("En GitHub está el commit que cerró el merge", merge_commit),
        ("`notas.md` quedó sin marcas de conflicto", no_markers),
    ], ns)


# ---------------------------------------------------------------- P3
def p3(ns):
    def readme(ns):
        content = gh.text(*_where(ns), "README.md") or ""
        lines = [line.strip() for line in content.splitlines()]
        assert any(line.startswith("# ") for line in lines), "el README no tiene un título que empiece con `# `"
        for section in ("## Qué es", "## Cómo usarlo"):
            assert section in lines, f"el README no tiene la sección `{section}`"

    def gitignore(ns):
        content = gh.text(*_where(ns), ".gitignore")
        assert content is not None, "no encuentro `.gitignore` en GitHub"
        lines = {line.strip() for line in content.splitlines()}
        for entry in (".env", "__pycache__/"):
            assert entry in lines, f"`.gitignore` no tiene la línea `{entry}`"

    def program(ns):
        content = gh.text(*_where(ns), "hola.py")
        assert content is not None, "no encuentro `hola.py` en GitHub"
        assert "print" in content and "Hola, GitHub" in content, "`hola.py` debe mostrar `Hola, GitHub` con `print`"

    def history(ns):
        own = [c for c in gh.commits(*_where(ns)) if len(c.get("parents", [])) < 2][:3]
        bad = [gh.message(c) for c in own if not gh.PREFIX.match(gh.message(c))]
        assert len(own) == 3, "tu repositorio tiene menos de tres commits que no son merge"
        assert not bad, f"estos commits no tienen prefijo convencional: {bad}"

    run("P3 · Construir", [
        ("El README tiene título y las dos secciones", readme),
        ("`.gitignore` ignora `.env` y `__pycache__/`", gitignore),
        ("`hola.py` muestra `Hola, GitHub`", program),
        ("Los tres últimos commits que no son merge tienen prefijo convencional", history),
    ], ns)
