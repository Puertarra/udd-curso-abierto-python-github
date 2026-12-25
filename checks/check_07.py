"""Self-checks for notebook 07 · for e iteración idiomática.

© 2026 Andrés Leiva-Araos. Código bajo licencia MIT (ver LICENSE-CODE).
"""
from checks._core import need, own_tests, rerun, run


# ---------------------------------------------------------------- P0
def p0(ns):
    def prediction(ns):
        need(ns, "my_prediction", int)

    def bolivia(ns):
        assert need(ns, "populations", dict).get("Bolivia") == 12.4, "falta `\"Bolivia\": 12.4` en `populations`"

    def kept(ns):
        populations = need(ns, "populations", dict)
        assert len(populations) == 4, f"`populations` tiene {len(populations)} países y debería tener 4"

    notes = []
    if isinstance(ns.get("my_prediction"), int) and not isinstance(ns.get("my_prediction"), bool):
        notes.append(f"Predijiste {ns['my_prediction']} líneas; antes del cambio eran 3, una por país.")
    run("P0 · Ejecutar", [("Registraste tu predicción", prediction), ("Agregaste Bolivia", bolivia),
                          ("Los otros países siguen ahí", kept)], ns, notes)


# ---------------------------------------------------------------- P1
def _words(sentence):
    words = sentence.split()
    return ([w for w in words if w.lower().startswith("p")], [w for w in words if len(w) % 2 == 0], [w[0] for w in words])


def p1(ns):
    names = ("p_words", "even_words", "first_letters")

    def current(ns):
        for name, value in zip(names, _words(need(ns, "sentence", str))):
            assert need(ns, name, list) == value, f"`{name}` vale {ns[name]!r} y debería valer {value!r}"

    def other(ns):
        sentence = "Pedro pinta paredes de colores, pero nunca puertas."
        scope = rerun(ns, "# P1 · Completar", {"sentence": sentence})
        for name, value in zip(names, _words(sentence)):
            assert scope.get(name) == value, f"con otra frase, `{name}` da {scope.get(name)!r} y debería dar {value!r}"

    run("P1 · Completar", [("Las tres listas son correctas", current), ("También con otra frase", other)], ns)


# ---------------------------------------------------------------- P2
def _extremes(products):
    prices = [p for _, p in products]
    return [n for n, p in products if p == max(prices)], [n for n, p in products if p == min(prices)]


def p2(ns):
    def current(ns):
        expected = _extremes(need(ns, "products", list))
        got = (need(ns, "most_expensive", list), need(ns, "cheapest", list))
        assert got == expected, f"obtienes {got} y deberías obtener {expected}"

    def others(ns):
        for products in ([("a", 5)], [("a", 1), ("b", 9), ("c", 9), ("d", 1), ("e", 4)], [("x", 7), ("y", 3)]):
            scope = rerun(ns, "# P2 · Modificar", {"products": products})
            got, expected = (scope.get("most_expensive"), scope.get("cheapest")), _extremes(products)
            assert got == expected, f"con {products} obtienes {got} y deberías obtener {expected}"

    run("P2 · Modificar", [("Correcto con los productos de la celda, incluidos los empates", current),
                           ("También con otras listas", others)], ns)


# ---------------------------------------------------------------- P3
def _summary(sales):
    revenue, units, big = {}, {}, []
    for product, category, qty, price in sales:
        revenue[category] = revenue.get(category, 0) + qty * price
        units[product] = units.get(product, 0) + qty
        if qty * price >= 1_000_000 and product not in big:
            big.append(product)
    best = max(revenue.values())
    return revenue, units, sorted(c for c, r in revenue.items() if r == best)[0], big


NAMES = ("revenue_by_category", "units_by_product", "top_category", "big_sales")
OTHER_SALES = [("silla", "muebles", 4, 300000), ("mesa", "muebles", 1, 200000), ("lámpara", "deco", 10, 140000),
               ("silla", "muebles", 1, 300000), ("cuadro", "deco", 1, 1200000)]


def p3(ns):
    def current(ns):
        for name, value in zip(NAMES, _summary(need(ns, "sales", list))):
            assert need(ns, name) == value, f"`{name}` vale {ns[name]!r} y debería valer {value!r}"

    def other(ns):
        scope = rerun(ns, "# P3 · Construir", {"sales": OTHER_SALES})
        for name, value in zip(NAMES, _summary(OTHER_SALES)):
            assert scope.get(name) == value, f"con otras ventas, `{name}` da {scope.get(name)!r} y debería dar {value!r}"

    def tie(ns):
        sales = [("a", "zeta", 1, 500), ("b", "alfa", 1, 500)]
        scope = rerun(ns, "# P3 · Construir", {"sales": sales})
        assert scope.get("top_category") == "alfa", f"con un empate, `top_category` da {scope.get('top_category')!r} y debería dar 'alfa'"

    run("P3 · Construir", [("Las cuatro variables son correctas", current), ("También con otras ventas", other),
                           ("El empate se resuelve por orden alfabético", tie), ("Escribiste al menos dos pruebas propias y pasan", own_tests)], ns)
