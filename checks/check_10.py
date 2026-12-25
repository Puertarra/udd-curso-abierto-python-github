"""Self-checks for notebook 10 · Archivos, excepciones y depuración.

© 2026 Andrés Leiva-Araos. Código bajo licencia MIT (ver LICENSE-CODE).
"""
import pathlib
import re
import tempfile

from checks._core import need, own_tests, run
from checks.check_08 import expect, function


def _tmp_file(text):
    tmp = tempfile.TemporaryDirectory()
    path = pathlib.Path(tmp.name) / "datos.txt"
    path.write_text(text, encoding="utf-8")
    return tmp, path


# ---------------------------------------------------------------- P0
def p0(ns):
    def prediction(ns):
        need(ns, "my_prediction", int)

    def clean(ns):
        expected = (ns["DATA"] / "examen.txt").read_text(encoding="utf-8").splitlines()
        assert need(ns, "clean_lines", list) == expected, "`clean_lines` no tiene las líneas del examen sin el salto de línea"

    notes = []
    if isinstance(ns.get("my_prediction"), int) and not isinstance(ns.get("my_prediction"), bool):
        notes.append(f"Predijiste {ns['my_prediction']} líneas; el archivo tiene 7.")
    run("P0 · Ejecutar", [("Registraste tu predicción", prediction), ("`clean_lines` no tiene los `\\n`", clean)], ns, notes)


# ---------------------------------------------------------------- P1
def p1(ns):
    def real_file(ns):
        got = function(ns, "read_populations")(ns["DATA"] / "poblaciones.txt")
        assert isinstance(got, dict), f"`read_populations` devuelve {type(got).__name__} y debería devolver un dict"
        assert len(got) == 10, f"el diccionario tiene {len(got)} país(es) y debería tener 10"
        for name, value in (("China", 1338), ("Estados Unidos", 309), ("Bangladesh", 158), ("Japon", 127)):
            assert got.get(name) == value, f"`{name}` vale {got.get(name)!r} y debería valer {value}"

    def other_file(ns):
        tmp, path = _tmp_file("Chile 19\n\nReino Unido,67\nIndia 1.428")
        with tmp:
            got = function(ns, "read_populations")(path)
        assert got == {"Chile": 19, "Reino Unido": 67, "India": 1428}, f"con otro archivo devuelve {got!r}"

    run("P1 · Completar", [("Lee bien `poblaciones.txt`, con su coma y su última línea", real_file),
                           ("También otro archivo con líneas vacías y nombres de dos palabras", other_file)], ns)


# ---------------------------------------------------------------- P2
def _raises(fn, value, kind):
    try:
        fn(value)
    except kind as exc:
        assert str(exc).strip(), f"`is_leap({value!r})` lanza {kind.__name__} pero sin mensaje"
        return
    except Exception as exc:  # noqa: BLE001
        raise AssertionError(f"`is_leap({value!r})` lanza {type(exc).__name__} y debería lanzar {kind.__name__}")
    raise AssertionError(f"`is_leap({value!r})` no lanza ningún error y debería lanzar {kind.__name__}")


def p2(ns):
    def same_results(ns):
        fn = function(ns, "is_leap")
        for year in (2024, 2023, 1900, 2000, 1583):
            expect(fn, (year,), year % 4 == 0 and (year % 100 != 0 or year % 400 == 0))

    def type_error(ns):
        for value in ("2024", 2024.0, True, None):
            _raises(function(ns, "is_leap"), value, TypeError)

    def value_error(ns):
        for value in (1582, 1200, -4):
            _raises(function(ns, "is_leap"), value, ValueError)

    run("P2 · Modificar", [("Con años válidos responde lo mismo que antes", same_results),
                           ("Lanza `TypeError` con textos, decimales, booleanos y `None`", type_error),
                           ("Lanza `ValueError` con años anteriores a 1583", value_error)], ns)


# ---------------------------------------------------------------- P3
def _line_numbers(errors):
    numbers = []
    for error in errors:
        match = re.match(r"línea (\d+): \S", error)
        assert match, f"el error {error!r} no empieza con 'línea N: ' seguido de una explicación"
        numbers.append(int(match.group(1)))
    return numbers


def _compare(got, total, valid, lines, context):
    assert isinstance(got, dict), f"`summarize_orders` devuelve {type(got).__name__} y debería devolver un dict{context}"
    assert got.get("total") == total, f"`total` vale {got.get('total')!r} y debería valer {total}{context}"
    assert got.get("valid") == valid, f"`valid` vale {got.get('valid')!r} y debería valer {valid}{context}"
    assert _line_numbers(got.get("errors", [])) == lines, f"los errores están en las líneas {_line_numbers(got.get('errors', []))} y deberían estar en {lines}{context}"


def p3(ns):
    def real_file(ns):
        _compare(function(ns, "summarize_orders")(ns["DATA"] / "pedidos.txt"), 1443860, 4, [5, 6, 7], "")

    def other_file(ns):
        tmp, path = _tmp_file("#x\nA;1;100\nB;-2;50\nC;3;-1\nD;2\n\n E ; 10 ; 5 \nF;2;3;4\nG;dos;1\nH;1;0\n")
        with tmp:
            got = function(ns, "summarize_orders")(path)
        _compare(got, 150, 3, [3, 4, 5, 8, 9], " con un archivo de prueba")

    def missing(ns):
        try:
            function(ns, "summarize_orders")(pathlib.Path("no_existe_este_archivo.txt"))
        except FileNotFoundError:
            return
        except Exception as exc:  # noqa: BLE001
            raise AssertionError(f"con un archivo que no existe lanza {type(exc).__name__} y debería lanzar FileNotFoundError")
        raise AssertionError("con un archivo que no existe no lanza error: debería lanzar FileNotFoundError")

    run("P3 · Construir", [("Resume bien `pedidos.txt`", real_file), ("Resume bien otro archivo con errores de todo tipo", other_file),
                           ("Si el archivo no existe, lanza `FileNotFoundError`", missing), ("Escribiste al menos dos pruebas propias y pasan", own_tests)], ns)
