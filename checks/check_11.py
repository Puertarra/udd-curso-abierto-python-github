"""Self-checks for notebook 11 · Clases y objetos.

© 2026 Andrés Leiva-Araos. Código bajo licencia MIT (ver LICENSE-CODE).
"""
import math

from checks._core import need, own_tests, run
from checks.check_08 import _receipt


def cls(ns, name):
    value = need(ns, name)
    assert isinstance(value, type), f"`{name}` no es una clase: ¿ejecutaste la celda que la define?"
    return value


def _raises(fn, kind, description):
    try:
        fn()
    except kind:
        return
    except Exception as exc:  # noqa: BLE001
        raise AssertionError(f"{description} lanza {type(exc).__name__} y debería lanzar {kind.__name__}")
    raise AssertionError(f"{description} no lanza error y debería lanzar {kind.__name__}")


# ---------------------------------------------------------------- P0
def p0(ns):
    def prediction(ns):
        need(ns, "my_prediction", str)

    def perimeter(ns):
        Triangle = cls(ns, "Triangle")
        for sides in ((3, 4, 5), (2, 2, 2), (1, 1, 1.5)):
            t = Triangle(*sides)
            assert hasattr(t, "perimeter"), "la clase `Triangle` no tiene el método `perimeter`"
            assert t.perimeter() == sum(sides), f"`Triangle{sides}.perimeter()` da {t.perimeter()!r} y debería dar {sum(sides)}"

    def kinds_kept(ns):
        Triangle = cls(ns, "Triangle")
        for sides, kind in (((2, 2, 2), "equilátero"), ((2, 2, 3), "isósceles"), ((3, 4, 5), "escaleno")):
            assert Triangle(*sides).kind() == kind, f"`Triangle{sides}.kind()` debería seguir dando {kind!r}"

    notes = []
    if isinstance(ns.get("my_prediction"), str):
        notes.append(f"Predijiste {ns['my_prediction']!r}; un triángulo de lados 3, 4 y 5 es 'escaleno'.")
    run("P0 · Ejecutar", [("Registraste tu predicción, entre comillas", prediction), ("`perimeter()` suma los tres lados", perimeter),
                          ("`kind()` sigue funcionando", kinds_kept)], ns, notes)


# ---------------------------------------------------------------- P1
def p1(ns):
    def volume(ns):
        Sphere = cls(ns, "Sphere")
        for r in (1, 2, 0.5, 10):
            expected = round(4 / 3 * math.pi * r ** 3, 2)
            assert Sphere(r).volume() == expected, f"`Sphere({r}).volume()` da {Sphere(r).volume()!r} y debería dar {expected}"

    def area(ns):
        Sphere = cls(ns, "Sphere")
        for r in (1, 2, 0.5, 10):
            expected = round(4 * math.pi * r ** 2, 2)
            assert Sphere(r).surface_area() == expected, f"`Sphere({r}).surface_area()` da {Sphere(r).surface_area()!r} y debería dar {expected}"

    run("P1 · Completar", [("`volume()` es correcto con cuatro radios", volume), ("`surface_area()` es correcto con cuatro radios", area)], ns)


# ---------------------------------------------------------------- P2
def p2(ns):
    def secret_in_range(ns):
        Game = cls(ns, "GuessingGame")
        for seed in range(20):
            g = Game(5, 9, seed=seed)
            assert 5 <= g.secret <= 9, f"con low=5 y high=9 el secreto fue {g.secret}"
        assert Game(1, 100, seed=3).secret == Game(1, 100, seed=3).secret, "con la misma semilla, el secreto debe ser el mismo"

    def answers(ns):
        g = cls(ns, "GuessingGame")(1, 100, seed=11)
        s = g.secret
        assert g.guess(s - 1) == "mayor", "si el secreto es mayor que el intento, `guess` debe devolver 'mayor'"
        assert g.guess(s + 1) == "menor", "si el secreto es menor que el intento, `guess` debe devolver 'menor'"
        assert g.guess(s) == "correcto", "si acierta, `guess` debe devolver 'correcto'"
        assert g.attempts == 3, f"después de tres intentos, `attempts` vale {g.attempts}"

    def reset(ns):
        g = cls(ns, "GuessingGame")(1, 1000, seed=5)
        g.guess(1)
        g.reset()
        assert g.attempts == 0, "`reset()` debe dejar `attempts` en 0"
        assert 1 <= g.secret <= 1000, "`reset()` debe elegir un secreto dentro del rango"

    run("P2 · Modificar", [("El secreto respeta el rango y la semilla", secret_in_range),
                           ("`guess` devuelve 'mayor', 'menor' o 'correcto' y cuenta intentos", answers),
                           ("`reset` reinicia el juego", reset)], ns)


# ---------------------------------------------------------------- P3
def p3(ns):
    def basics(ns):
        cart = cls(ns, "ShoppingCart")()
        cart.add("A", 1000)
        cart.add("B", 250, 4)
        cart.add("A", 1000, 2)
        assert len(cart) == 7, f"`len(cart)` da {len(cart)} y debería dar 7 unidades"
        assert cart.subtotal() == 4000, f"`subtotal()` da {cart.subtotal()} y debería dar 4000"
        assert cart.total() == 4000 and cart.total(15) == 3400, f"`total(15)` da {cart.total(15)} y debería dar 3400"
        cart.remove("B")
        assert len(cart) == 3 and cart.subtotal() == 3000, "después de `remove(\"B\")` deberían quedar 3 unidades y 3000"

    def errors(ns):
        Cart = cls(ns, "ShoppingCart")
        cart = Cart()
        _raises(lambda: cart.add("x", 100, 0), ValueError, "`add(\"x\", 100, 0)`")
        _raises(lambda: cart.add("x", -1), ValueError, "`add(\"x\", -1)`")
        _raises(lambda: cart.remove("no está"), KeyError, "`remove` de un producto que no está")

    def receipt(ns):
        cart = cls(ns, "ShoppingCart")()
        items = [("Notebook 14 pulgadas", 649990, 1), ("Mouse inalámbrico", 12990, 3)]
        cart.add(items[0][0], items[0][1])
        cart.add(items[1][0], items[1][1], 2)
        cart.add(items[1][0], items[1][1], 1)
        got, expected = cart.receipt(20), _receipt(items, 20)
        for number, (mine, want) in enumerate(zip(got.split("\n"), expected.split("\n")), 1):
            assert mine == want, f"la línea {number} de la boleta no coincide\n        tu línea:  {mine!r}\n        esperada:  {want!r}"
        assert got.count("\n") == expected.count("\n"), "la boleta no tiene la cantidad de líneas esperada"

    run("P3 · Construir", [("Agrega, suma, descuenta, quita y cuenta unidades", basics),
                           ("Lanza `ValueError` y `KeyError` cuando corresponde", errors),
                           ("La boleta coincide con la del notebook 08", receipt), ("Escribiste al menos dos pruebas propias y pasan", own_tests)], ns)
