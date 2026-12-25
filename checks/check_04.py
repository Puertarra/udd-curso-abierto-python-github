"""Self-checks for notebook 04 · Strings y listas.

© 2026 Andrés Leiva-Araos. Código bajo licencia MIT (ver LICENSE-CODE).
"""
from checks._core import need, own_tests, rerun, run

OTHER_TEXT = "uno dos\ntres\ncuatro cinco seis\nsiete\nocho nueve\nfin del texto de prueba"
OTHER_RUTS = ["1234567-4", "76.543.210-3", "10000013-k"]
OTHER_LINES = [" 76543210-3 ;JUAN  pablo ROJAS ; JP.Rojas@Correo.COM ;+56912345678",
               "1.234.567-4;  maría josé díaz ; mjd@UDD.cl  ;  9 8765 4321  "]


def _rut(raw):
    clean = raw.strip().replace(".", "").upper()
    body, digit = clean.split("-")
    return f"{int(body):,}".replace(",", ".") + "-" + digit


def _record(line):
    rut, name, email, phone = line.split(";")
    digits = phone.replace("+56", "").replace(" ", "")
    return [_rut(rut), name.strip().title(), email.strip().lower(), f"+56 {digits[0]} {digits[1:5]} {digits[5:]}"]


# ---------------------------------------------------------------- P0
def p0(ns):
    def prediction(ns):
        need(ns, "my_prediction", str)

    def clean(ns):
        raw = need(ns, "raw_name", str)
        assert need(ns, "clean_name", str) == raw.strip().title(), "`clean_name` no es `raw_name.strip().title()`"

    def first(ns):
        got = need(ns, "first_name", str)
        assert got == ns["clean_name"].split()[0], f"`first_name` vale {got!r} y debería ser el primer nombre de `clean_name`"

    notes = []
    if isinstance(ns.get("my_prediction"), str) and isinstance(ns.get("clean_name"), str):
        hit = ns["my_prediction"] == ns["clean_name"]
        notes.append(f"Predijiste {ns['my_prediction']!r}; el resultado fue {ns['clean_name']!r}. "
                     + ("¡Acertaste!" if hit else "Si no coincidió, revisa qué hace `title()` con las tildes y las mayúsculas."))
    run("P0 · Ejecutar", [
        ("Registraste tu predicción, entre comillas", prediction),
        ("`clean_name` es el nombre limpio", clean),
        ("Agregaste `first_name` con el primer nombre", first),
    ], ns, notes)


# ---------------------------------------------------------------- P1
def _exam(text):
    lines = text.split("\n")
    return lines, len(lines), lines[4], len(lines[-1].split())


def p1(ns):
    names = ("exam_lines", "n_lines", "fifth_line", "last_word_count")

    def values(ns):
        expected = _exam(need(ns, "exam_text", str))
        for name, value in zip(names, expected):
            assert need(ns, name) == value, f"`{name}` vale {ns[name]!r} y debería valer {value!r}"

    def other_text(ns):
        scope = rerun(ns, "# P1 · Completar", {"exam_text": OTHER_TEXT})
        for name, value in zip(names, _exam(OTHER_TEXT)):
            assert scope.get(name) == value, f"con otro texto, `{name}` da {scope.get(name)!r} en vez de {value!r}: ¿escribiste algo a mano?"

    run("P1 · Completar", [
        ("Las cuatro variables son correctas con el texto del examen", values),
        ("También funcionan con otro texto", other_text),
    ], ns)


# ---------------------------------------------------------------- P2
def p2(ns):
    def current(ns):
        rut = need(ns, "rut", str)
        got, expected = need(ns, "formatted", str), _rut(rut)
        assert got == expected, f"con {rut!r}, `formatted` vale {got!r} y debería valer {expected!r}"

    def others(ns):
        for rut in OTHER_RUTS:
            got, expected = rerun(ns, "# P2 · Modificar", {"rut": rut}).get("formatted"), _rut(rut)
            assert got == expected, f"con {rut!r} tu código da {got!r} y debería dar {expected!r}"

    run("P2 · Modificar", [
        ("Funciona con el RUT de la celda", current),
        ("Funciona con RUT con y sin puntos, y con `k` minúscula", others),
    ], ns)


# ---------------------------------------------------------------- P3
def p3(ns):
    def is_list(ns):
        record = need(ns, "record", list)
        assert len(record) == 4, f"`record` tiene {len(record)} elementos y debe tener 4"
        assert all(isinstance(x, str) for x in record), "los cuatro elementos de `record` deben ser strings"

    def fields(ns):
        expected = _record(need(ns, "raw_line", str))
        labels = ("el RUT", "el nombre", "el correo", "el teléfono")
        for label, got, want in zip(labels, need(ns, "record", list), expected):
            assert got == want, f"{label} quedó {got!r} y debería quedar {want!r}"

    def others(ns):
        for line in OTHER_LINES:
            got, expected = rerun(ns, "# P3 · Construir", {"raw_line": line}).get("record"), _record(line)
            assert got == expected, f"con el registro {line!r}\n        tu código da:  {got!r}\n        esperado:      {expected!r}"

    run("P3 · Construir", [
        ("`record` es una lista de cuatro strings", is_list),
        ("Cada campo cumple su regla", fields),
        ("Funciona con otros registros y formatos de teléfono", others), ("Escribiste al menos dos pruebas propias y pasan", own_tests)], ns)
