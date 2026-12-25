"""Self-checks for notebook 08 · Funciones y alcance.

From this notebook on, the checks call the student's functions with many inputs.

© 2026 Andrés Leiva-Araos. Código bajo licencia MIT (ver LICENSE-CODE).
"""
from checks._core import clp, need, own_tests, run


def function(ns, name):
    fn = need(ns, name)
    assert callable(fn), f"`{name}` no es una función: ¿ejecutaste la celda que la define?"
    return fn


def expect(fn, args, expected, kwargs=None):
    got = fn(*args, **(kwargs or {}))
    call = ", ".join([repr(a) for a in args] + [f"{k}={v!r}" for k, v in (kwargs or {}).items()])
    assert got is not None, f"`{fn.__name__}({call})` devuelve `None`: ¿usaste `print` en vez de `return`?"
    assert got == expected, f"`{fn.__name__}({call})` devuelve {got!r} y debería devolver {expected!r}"


# ---------------------------------------------------------------- P0
def p0(ns):
    def prediction(ns):
        need(ns, "my_prediction", str)

    def default(ns):
        expect(function(ns, "format_clp"), (1500000,), "$1.500.000")

    def symbol(ns):
        expect(function(ns, "format_clp"), (1500,), "CLP 1.500", {"symbol": "CLP "})

    notes = []
    if isinstance(ns.get("my_prediction"), str):
        notes.append(f"Predijiste {ns['my_prediction']!r}; la función devuelve '$1.500.000'.")
    run("P0 · Ejecutar", [("Registraste tu predicción, entre comillas", prediction),
                          ("`format_clp` sigue funcionando como antes", default),
                          ("Acepta el parámetro `symbol`", symbol)], ns, notes)


# ---------------------------------------------------------------- P1
def p1(ns):
    def leap(ns):
        fn = function(ns, "is_leap")
        for year in (2024, 2023, 1900, 2000, 2100, 2400):
            expect(fn, (year,), year % 4 == 0 and (year % 100 != 0 or year % 400 == 0))

    def fahrenheit(ns):
        fn = function(ns, "celsius_to_fahrenheit")
        for celsius in (0, 100, -40, 36.6):
            got = fn(celsius)
            assert got is not None, "`celsius_to_fahrenheit` devuelve `None`"
            assert abs(got - (celsius * 1.8 + 32)) < 1e-9, f"`celsius_to_fahrenheit({celsius})` devuelve {got!r} y debería devolver {celsius * 1.8 + 32}"

    run("P1 · Completar", [("`is_leap` es correcta con seis años", leap),
                           ("`celsius_to_fahrenheit` es correcta con cuatro temperaturas", fahrenheit)], ns)


# ---------------------------------------------------------------- P2
def p2(ns):
    def returns_list(ns):
        fn = function(ns, "multiplication_table")
        for n in (1, 7, 10):
            expect(fn, (n,), [f"{i:>2} x {n} = {i * n:>3}" for i in range(1, 11)])

    def invalid(ns):
        fn = function(ns, "multiplication_table")
        for n in (0, 11, -3):
            got = fn(n)
            assert got == [], f"`multiplication_table({n})` devuelve {got!r} y debería devolver []"

    run("P2 · Modificar", [("Devuelve la tabla como lista de strings", returns_list),
                           ("Devuelve [] si n no está entre 1 y 10", invalid)], ns)


# ---------------------------------------------------------------- P3
def _line(label, amount):
    text = ("-" if amount < 0 else "") + clp(abs(amount))
    return f"{label:<28}{text:>13}"


def _receipt(items, discount_percent):
    lines = [_line(f"{n} x{q}", p * q) for n, p, q in items]
    subtotal = sum(p * q for _, p, q in items)
    discount = subtotal * discount_percent // 100
    total = subtotal - discount
    net = round(total / 1.19)
    lines += ["-" * 41, _line("Subtotal", subtotal), _line(f"Descuento {discount_percent}%", -discount),
              _line("Total", total), _line("Neto", net), _line("IVA 19%", total - net)]
    return "\n".join(lines)


ITEMS = [
    ([("Notebook 14 pulgadas", 649990, 1), ("Mouse inalámbrico", 12990, 3)], 20),
    ([("Cable USB-C", 4990, 2)], 0),
    ([("Silla", 89990, 4), ("Escritorio", 129990, 1), ("Lámpara", 19990, 2)], 15),
]


def p3(ns):
    def line(ns):
        fn = function(ns, "receipt_line")
        for label, amount in (("Total", 551168), ("Descuento 20%", -137792), ("Neto", 0), ("x", 1000000)):
            expect(fn, (label, amount), _line(label, amount))

    def receipts(ns):
        fn = function(ns, "build_receipt")
        for items, discount in ITEMS:
            got = fn(items, discount)
            assert isinstance(got, str), f"`build_receipt` devuelve {type(got).__name__} y debería devolver un str"
            for number, (mine, expected) in enumerate(zip(got.split("\n"), _receipt(items, discount).split("\n")), 1):
                assert mine == expected, (f"con {len(items)} producto(s), la línea {number} no coincide\n"
                                          f"        tu línea:  {mine!r}\n        esperada:  {expected!r}")
            assert got.count("\n") == len(items) + 5, f"con {len(items)} producto(s) la boleta debe tener {len(items) + 6} líneas"

    run("P3 · Construir", [("`receipt_line` formatea montos positivos, negativos y cero", line),
                           ("`build_receipt` funciona con uno, dos y tres productos", receipts), ("Escribiste al menos dos pruebas propias y pasan", own_tests)], ns)
