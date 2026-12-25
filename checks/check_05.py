"""Self-checks for notebook 05 · Diccionarios, tuplas y conjuntos.

© 2026 Andrés Leiva-Araos. Código bajo licencia MIT (ver LICENSE-CODE).
"""
import copy

from checks._core import need, own_tests, rerun, run


# ---------------------------------------------------------------- P0
def p0(ns):
    def prediction(ns):
        need(ns, "my_prediction", int)

    def monitor(ns):
        catalog = need(ns, "catalog", dict)
        assert catalog.get("monitor") == 159990, "`catalog` no tiene el `\"monitor\"` con precio 159990"

    def others_kept(ns):
        catalog = need(ns, "catalog", dict)
        for name, price in {"notebook": 649990, "mouse": 12990, "teclado": 24990}.items():
            assert catalog.get(name) == price, f"el precio de `{name}` cambió o falta"

    notes = []
    if isinstance(ns.get("my_prediction"), int) and not isinstance(ns.get("my_prediction"), bool):
        notes.append(f"Predijiste {ns['my_prediction']}; antes del cambio la celda mostraba 0, porque `get` devuelve "
                     "el valor por defecto cuando la llave no existe.")
    run("P0 · Ejecutar", [
        ("Registraste tu predicción", prediction),
        ("Agregaste el monitor con su precio", monitor),
        ("Los demás precios no cambiaron", others_kept),
    ], ns, notes)


# ---------------------------------------------------------------- P1
def _sale(stock, sold):
    stock = dict(stock)
    product, quantity = sold
    stock[product] -= quantity
    return stock, sum(stock.values()), "monitor" in stock


def p1(ns):
    names = ("stock", "units_total", "has_monitor")

    def unpacked(ns):
        sold = need(ns, "sold", tuple)
        assert (need(ns, "product", str), need(ns, "quantity", int)) == sold, "`product` y `quantity` no son los valores de `sold`"

    def results(ns):
        scope = rerun(ns, "# P1 · Completar", {})  # same data, fresh run: avoids discounting twice
        expected = _sale({"notebook": 5, "mouse": 40, "teclado": 12}, ("mouse", 3))
        for name, value in zip(names, expected):
            assert scope.get(name) == value, f"`{name}` da {scope.get(name)!r} y debería dar {value!r}"

    def other_data(ns):
        stock, sold = {"monitor": 4, "teclado": 9}, ("teclado", 2)
        scope = rerun(ns, "# P1 · Completar", {"stock": stock, "sold": sold})
        for name, value in zip(names, _sale(stock, sold)):
            assert scope.get(name) == value, f"con otros datos, `{name}` da {scope.get(name)!r} y debería dar {value!r}"

    run("P1 · Completar", [
        ("Desempaquetaste la venta", unpacked),
        ("El stock, el total y `has_monitor` son correctos", results),
        ("También funciona con otro stock y otra venta", other_data),
    ], ns)


# ---------------------------------------------------------------- P2
BASE_PRODUCTS = {"A1": {"name": "Notebook", "price": 649990, "tags": {"computación"}},
                 "B7": {"name": "Mouse", "price": 12990, "tags": {"accesorios"}}}


def _update(products, sku, increase):
    products = copy.deepcopy(products)
    old = products[sku]["price"]
    new = round(old * (1 + increase / 100))
    products[sku]["price"] = new
    products[sku]["tags"].add("precio actualizado")
    return products, (sku, old, new)


def _check_scope(scope, products, sku, increase):
    expected_products, expected_history = _update(products, sku, increase)
    got = scope.get("products", {}).get(sku, {})
    assert got.get("price") == expected_products[sku]["price"], \
        f"el precio de {sku} quedó en {got.get('price')!r} y debería quedar en {expected_products[sku]['price']}"
    assert "precio actualizado" in got.get("tags", set()), f"a {sku} le falta la etiqueta `\"precio actualizado\"`"
    assert scope.get("history") == expected_history, f"`history` vale {scope.get('history')!r} y debería valer {expected_history!r}"


def p2(ns):
    def same_data(ns):
        _check_scope(rerun(ns, "# P2 · Modificar", {}), BASE_PRODUCTS, "B7", 10)

    def other_data(ns):
        scope = rerun(ns, "# P2 · Modificar", {"sku": "A1", "increase": 5})
        _check_scope(scope, BASE_PRODUCTS, "A1", 5)

    run("P2 · Modificar", [
        ("Precio, etiqueta e historial correctos con los datos de la celda", same_data),
        ("También con otro producto y otro porcentaje", other_data),
    ], ns)


# ---------------------------------------------------------------- P3
def _report(valparaiso, santiago):
    v, s = set(valparaiso), set(santiago)
    return {"in_both": v & s, "only_valparaiso": v - s, "only_santiago": s - v,
            "total_units": sum(valparaiso.values()) + sum(santiago.values()), "catalog": sorted(v | s)}


def _compare(got, expected, context=""):
    assert isinstance(got, dict), f"`report` debe ser un diccionario{context}"
    for key, value in expected.items():
        assert key in got, f"a `report` le falta la llave {key!r}{context}"
        assert got[key] == value, f"`report[{key!r}]` vale {got[key]!r} y debería valer {value!r}{context}"


def p3(ns):
    def keys(ns):
        report = need(ns, "report", dict)
        missing = {"in_both", "only_valparaiso", "only_santiago", "total_units", "catalog"} - set(report)
        assert not missing, f"a `report` le faltan las llaves {sorted(missing)}"

    def values(ns):
        _compare(need(ns, "report", dict), _report(need(ns, "stock_valparaiso", dict), need(ns, "stock_santiago", dict)))

    def other_data(ns):
        v, s = {"cable": 0, "mouse": 2}, {"mouse": 1, "parlante": 7, "cable": 3}
        scope = rerun(ns, "# P3 · Construir", {"stock_valparaiso": v, "stock_santiago": s})
        _compare(scope.get("report"), _report(v, s), " con otros stocks")

    run("P3 · Construir", [
        ("`report` tiene las cinco llaves", keys),
        ("Los valores son correctos", values),
        ("También funciona con otros stocks", other_data), ("Escribiste al menos dos pruebas propias y pasan", own_tests)], ns)
