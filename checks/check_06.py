"""Self-checks for notebook 06 · Booleanos, if y while.

© 2026 Andrés Leiva-Araos. Código bajo licencia MIT (ver LICENSE-CODE).
"""
import math

from checks._core import need, own_tests, rerun, run


# ---------------------------------------------------------------- P0
def p0(ns):
    def prediction(ns):
        need(ns, "my_prediction", int)

    def threshold(ns):
        assert need(ns, "free_shipping_from", int) == 40000, "`free_shipping_from` debe quedar en 40000"

    def shipping(ns):
        total, limit = need(ns, "total", int), need(ns, "free_shipping_from", int)
        expected = 0 if total >= limit else 3990
        assert need(ns, "shipping", int) == expected, f"`shipping` vale {ns['shipping']} y debería valer {expected}: ¿volviste a ejecutar la celda?"

    notes = []
    if isinstance(ns.get("my_prediction"), int) and not isinstance(ns.get("my_prediction"), bool):
        notes.append(f"Predijiste {ns['my_prediction']}; con el límite original (50.000) el despacho costaba 3990, "
                     "porque 45.000 no llega al límite.")
    run("P0 · Ejecutar", [
        ("Registraste tu predicción", prediction),
        ("Bajaste el límite a 40.000", threshold),
        ("`shipping` corresponde al límite nuevo", shipping),
    ], ns, notes)


# ---------------------------------------------------------------- P1
def _leap(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def p1(ns):
    def current(ns):
        year = need(ns, "year", int)
        assert need(ns, "is_leap", bool) == _leap(year), f"para {year}, `is_leap` debería ser {_leap(year)}"

    def others(ns):
        for year in (1900, 2000, 2023, 2100, 2400, 1996):
            got = rerun(ns, "# P1 · Completar", {"year": year}).get("is_leap")
            assert got == _leap(year), f"para {year} tu expresión da {got} y debería dar {_leap(year)}"

    run("P1 · Completar", [
        ("`is_leap` es correcto para el año de la celda", current),
        ("También para 1900, 2000, 2023, 2100, 2400 y 1996", others),
    ], ns)


# ---------------------------------------------------------------- P2
def _count(limit):
    n = total = 0
    while total < limit:
        n += 1
        total += n
    return n, total


def p2(ns):
    def current(ns):
        need(ns, "last_number", int)
        scope = rerun(ns, "# P2 · Modificar", {})  # fresh run: P0 also defines a variable called total
        last, total = _count(scope.get("limit", 50))
        assert scope.get("total") == total, f"`total` vale {scope.get('total')!r} y debería valer {total}"
        assert scope.get("last_number") == last, f"`last_number` vale {scope.get('last_number')!r} y debería valer {last}"

    def others(ns):
        for limit in (1, 100, 500):
            scope = rerun(ns, "# P2 · Modificar", {"limit": limit})
            last, total = _count(limit)
            assert (scope.get("last_number"), scope.get("total")) == (last, total), \
                f"con limit = {limit} obtienes {(scope.get('last_number'), scope.get('total'))} y deberías obtener {(last, total)}"

    run("P2 · Modificar", [
        ("`total` y `last_number` son correctos con limit = 50", current),
        ("También con otros límites", others),
    ], ns)


# ---------------------------------------------------------------- P3
BASE = {"RM": 2990, "V": 3990, "otra": 5990}
DAYS = {"RM": 1, "V": 2, "otra": 4}
CASES = [(42000, "V", False, 12.5), (42000, "V", True, 12.5), (20000, "RM", True, 3), (60000, "otra", False, 25),
         (10000, "otra", False, 20.0), (35000, "RM", False, 10.01), (1000, "XX", False, 1)]


def _shipping(total, region, is_member, weight_kg):
    if region not in BASE:
        return None, None
    surcharge = math.ceil(max(weight_kg - 10, 0)) * 1000
    free = total >= 50000 or (is_member and total >= 30000)
    return (0 if free else BASE[region] + surcharge), DAYS[region] + (1 if weight_kg > 20 else 0)


def p3(ns):
    def defined(ns):
        need(ns, "shipping")
        need(ns, "delivery_days")

    def current(ns):
        expected = _shipping(ns["total"], ns["region"], ns["is_member"], ns["weight_kg"])
        got = (need(ns, "shipping"), need(ns, "delivery_days"))
        assert got == expected, f"con los datos de la celda obtienes {got} y deberías obtener {expected}"

    def cases(ns):
        for total, region, member, weight in CASES:
            scope = rerun(ns, "# P3 · Construir", {"total": total, "region": region, "is_member": member, "weight_kg": weight})
            got, expected = (scope.get("shipping"), scope.get("delivery_days")), _shipping(total, region, member, weight)
            assert got == expected, (f"con total={total}, region={region!r}, is_member={member}, weight_kg={weight}: "
                                     f"obtienes {got} y deberías obtener {expected}")

    run("P3 · Construir", [
        ("Calculaste `shipping` y `delivery_days`", defined),
        ("Son correctos con los datos de la celda", current),
        ("Son correctos en siete combinaciones de datos", cases), ("Escribiste al menos dos pruebas propias y pasan", own_tests)], ns)
