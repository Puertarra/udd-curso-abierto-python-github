"""Self-checks for notebook 01 · Entorno y primeros pasos.

© 2026 Andrés Leiva-Araos. Código bajo licencia MIT (ver LICENSE-CODE).
"""
from checks._core import clp, need, own_tests, run

NUMBER = (int, float)


# ---------------------------------------------------------------- P0
def p0(ns):
    def prediction(ns):
        need(ns, "my_prediction", NUMBER)

    def price_kept(ns):
        assert need(ns, "price", int) == 649990, "`price` debe seguir en 649990; el cambio pedido es solo el descuento"

    def discount_changed(ns):
        value = need(ns, "discount_percent", int)
        assert value == 20, f"`discount_percent` vale {value}; el cambio mínimo pide 20"

    def final_price_ok(ns):
        price, discount = need(ns, "price", int), need(ns, "discount_percent", int)
        got = need(ns, "final_price", int)
        expected = price - price * discount // 100
        assert got == expected, f"`final_price` vale {got} y debería valer {expected}: ¿ejecutaste la celda después del cambio?"

    notes = []
    if isinstance(ns.get("my_prediction"), NUMBER) and ns.get("my_prediction") is not Ellipsis:
        hit = ns["my_prediction"] == 552492
        notes.append(f"Tu predicción fue {ns['my_prediction']}; con 15 % de descuento el resultado era 552492. "
                     + ("¡Acertaste!" if hit else "Si no coincidió, revisa qué hace `//` antes de seguir."))
    run("P0 · Ejecutar", [
        ("Registraste tu predicción en `my_prediction`", prediction),
        ("El precio base no cambió", price_kept),
        ("Subiste el descuento a 20 %", discount_changed),
        ("`final_price` corresponde al precio con el descuento nuevo", final_price_ok),
    ], ns, notes)


# ---------------------------------------------------------------- P1
def p1(ns):
    def data_kept(ns):
        assert need(ns, "gross_price", int) == 519992, "`gross_price` debe seguir en 519992"
        assert need(ns, "VAT_RATE", float) == 0.19, "`VAT_RATE` debe seguir en 0.19"

    def net_ok(ns):
        gross, rate = need(ns, "gross_price", int), need(ns, "VAT_RATE", float)
        got = need(ns, "net_price", int)
        expected = round(gross / (1 + rate))
        assert got == expected, f"`net_price` vale {got} y debería valer {expected} (el precio con IVA es el neto por 1,19)"

    def vat_ok(ns):
        need(ns, "vat_amount", int)

    def adds_up(ns):
        net, vat, gross = need(ns, "net_price", int), need(ns, "vat_amount", int), need(ns, "gross_price", int)
        assert net + vat == gross, f"neto + IVA = {net + vat}, pero el precio con IVA es {gross}: falta o sobra {gross - net - vat} peso(s)"

    run("P1 · Completar", [
        ("Los datos del enunciado no cambiaron", data_kept),
        ("`net_price` es el precio sin IVA, redondeado al peso", net_ok),
        ("`vat_amount` es un número entero", vat_ok),
        ("Neto más IVA da exactamente el precio con IVA", adds_up),
    ], ns)


# ---------------------------------------------------------------- P2
def p2(ns):
    def is_text(ns):
        need(ns, "line", str)

    def width(ns):
        line = need(ns, "line", str)
        assert len(line) == 37, f"`line` mide {len(line)} caracteres y debe medir 37 (25 del producto y 12 del monto)"

    def item_part(ns):
        line, item = need(ns, "line", str), need(ns, "item", str)
        assert line[:25] == f"{item:<25}", f"los primeros 25 caracteres son {line[:25]!r} y deberían ser {f'{item:<25}'!r}"

    def amount_part(ns):
        line, amount = need(ns, "line", str), need(ns, "amount", int)
        expected = f"{clp(amount):>12}"
        assert line[25:] == expected, f"los últimos 12 caracteres son {line[25:]!r} y deberían ser {expected!r}"

    run("P2 · Modificar", [
        ("`line` es un texto", is_text),
        ("La línea mide 37 caracteres", width),
        ("El producto va a la izquierda en 25 caracteres", item_part),
        ("El monto va en pesos chilenos, a la derecha en 12 caracteres", amount_part),
    ], ns)


# ---------------------------------------------------------------- P3
LABEL, AMOUNT = 28, 13


def _expected_receipt(ns):
    items = [(need(ns, f"product_{i}", str), need(ns, f"unit_price_{i}", int), need(ns, f"quantity_{i}", int)) for i in (1, 2)]
    discount = need(ns, "discount_percent", int)
    subtotal = sum(price * qty for _, price, qty in items)
    discount_amount = subtotal * discount // 100
    total = subtotal - discount_amount
    net = round(total / 1.19)
    rows = [(f"{name} x{qty}", clp(price * qty)) for name, price, qty in items]
    rows += [None, ("Subtotal", clp(subtotal)), (f"Descuento {discount}%", "-" + clp(discount_amount)),
             ("Total", clp(total)), ("Neto", clp(net)), ("IVA 19%", clp(total - net))]
    return ["-" * (LABEL + AMOUNT) if row is None else f"{row[0]:<{LABEL}}{row[1]:>{AMOUNT}}" for row in rows]


def p3(ns):
    def is_text(ns):
        need(ns, "receipt", str)

    def eight_lines(ns):
        lines = need(ns, "receipt", str).split("\n")
        assert len(lines) == 8, f"`receipt` tiene {len(lines)} líneas y debe tener 8 (¿un salto de línea de más al final?)"

    def widths(ns):
        for number, line in enumerate(need(ns, "receipt", str).split("\n"), start=1):
            assert len(line) == 41, f"la línea {number} mide {len(line)} caracteres y debe medir 41: {line!r}"

    def content(ns):
        got = need(ns, "receipt", str).split("\n")
        for number, (expected, line) in enumerate(zip(_expected_receipt(ns), got), start=1):
            assert line == expected, f"la línea {number} no coincide\n        tu línea:  {line!r}\n        esperada:  {expected!r}"

    run("P3 · Construir", [
        ("`receipt` es un texto", is_text),
        ("Tiene 8 líneas", eight_lines),
        ("Cada línea mide 41 caracteres", widths),
        ("Montos, etiquetas y orden calzan con la especificación", content), ("Escribiste al menos dos pruebas propias y pasan", own_tests)], ns)
