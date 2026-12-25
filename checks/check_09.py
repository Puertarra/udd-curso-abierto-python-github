"""Self-checks for notebook 09 · Lambda, generadores y módulos.

© 2026 Andrés Leiva-Araos. Código bajo licencia MIT (ver LICENSE-CODE).
"""
import importlib.util
import inspect
import pathlib
import tempfile

from checks._core import need, own_tests, run
from checks.check_08 import expect, function


# ---------------------------------------------------------------- P0
def p0(ns):
    def prediction(ns):
        need(ns, "my_prediction", int)

    def gross(ns):
        expected = [round(p * 1.19) for p in need(ns, "net_prices", list)]
        assert need(ns, "gross_prices", list) == expected, f"`gross_prices` vale {ns['gross_prices']} y debería valer {expected}"

    def expensive(ns):
        expected = [p for p in need(ns, "gross_prices", list) if p > 2000]
        assert need(ns, "expensive", list) == expected, f"`expensive` vale {ns['expensive']} y debería valer {expected}"

    run("P0 · Ejecutar", [("Registraste tu predicción", prediction), ("`gross_prices` tiene el IVA aplicado", gross),
                          ("`expensive` tiene solo los precios mayores que 2.000", expensive)], ns)


# ---------------------------------------------------------------- P1
def p1(ns):
    def stock(ns):
        fn = function(ns, "by_stock_desc")
        data = [("a", 5), ("b", 40), ("c", 5), ("d", 12)]
        expect(fn, (data,), sorted(data, key=lambda x: x[1], reverse=True))

    def words(ns):
        fn = function(ns, "three_letter_words")
        text = "El sol de hoy ya no es una luz tan fría"
        expect(fn, (text,), [w for w in text.split() if len(w) == 3])

    def multiples(ns):
        fn = function(ns, "sum_multiples")
        for numbers in ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [15, 7, 11], []):
            expect(fn, (numbers,), sum(n for n in numbers if n % 3 == 0 or n % 5 == 0))

    run("P1 · Completar", [("`by_stock_desc` ordena de mayor a menor stock", stock),
                           ("`three_letter_words` filtra las palabras de tres caracteres", words),
                           ("`sum_multiples` suma los múltiplos de 3 o de 5", multiples)], ns)


# ---------------------------------------------------------------- P2
def p2(ns):
    def is_generator(ns):
        assert inspect.isgeneratorfunction(function(ns, "read_lines")), "`read_lines` todavía no es un generador: usa `yield`"

    def lines(ns):
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "pedidos.txt"
            path.write_text("  uno  \n\n dos\n   \ntres\n", encoding="utf-8")
            got = list(function(ns, "read_lines")(path))
        assert got == ["uno", "dos", "tres"], f"con un archivo de prueba, `read_lines` entrega {got!r} y debería entregar ['uno', 'dos', 'tres']"

    def count(ns):
        expected = sum(1 for line in (ns["DATA"] / "examen.txt").read_text(encoding="utf-8").splitlines() if line.strip())
        assert need(ns, "n_lines", int) == expected, f"`n_lines` vale {ns['n_lines']} y debería valer {expected}"

    run("P2 · Modificar", [("`read_lines` es un generador", is_generator),
                           ("Entrega las líneas sin espacios y salta las vacías", lines),
                           ("`n_lines` cuenta las líneas del examen", count)], ns)


# ---------------------------------------------------------------- P3
def _load():
    path = pathlib.Path.cwd() / "store_utils.py"
    assert path.exists(), "no encuentro `store_utils.py` en la carpeta del notebook: ¿ejecutaste la celda con `%%writefile`?"
    spec = importlib.util.spec_from_file_location("store_utils_check", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)  # always the version on disk
    return module


def p3(ns):
    def basics(ns):
        m = _load()
        expect(m.format_clp, (1500,), "$1.500")
        expect(m.format_clp, (1234567,), "$1.234.567")
        expect(m.apply_vat, (1000,), 1190)
        expect(m.apply_vat, (1000,), 1100, {"rate": 0.1})

    def parse(ns):
        m = _load()
        expect(m.parse_order, ("A1;2;649990",), ("A1", 2, 649990))
        expect(m.parse_order, (" B7 ; 3 ; 12990 ",), ("B7", 3, 12990))

    def generator(ns):
        m = _load()
        assert inspect.isgeneratorfunction(m.orders), "`orders` debe ser un generador: usa `yield`"
        lines = ["# encabezado", "A1;2;649990", "", "   ", "#comentario", " B7 ; 3 ; 12990 "]
        got = list(m.orders(lines))
        assert got == [("A1", 2, 649990), ("B7", 3, 12990)], f"`orders` entrega {got!r}"
        assert list(m.orders(iter(lines))) == got, "`orders` debe funcionar también con un iterador, no solo con listas"

    run("P3 · Construir", [("`format_clp` y `apply_vat` son correctas", basics),
                           ("`parse_order` separa y convierte los campos", parse),
                           ("`orders` es un generador que salta vacías y comentarios", generator), ("Escribiste al menos dos pruebas propias y pasan", own_tests)], ns)
