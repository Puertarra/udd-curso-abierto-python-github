"""Self-checks for notebook 12 · Proyecto final 1: archivos CSV.

© 2026 Andrés Leiva-Araos. Código bajo licencia MIT (ver LICENSE-CODE).
"""
import csv
import pathlib
import tempfile

from checks._core import need, own_tests, run
from checks.check_08 import expect, function

SAMPLE = ("id,first_name,last_name,email,gender,ip_address,city\n"
          "1,Ana,Rojas,ana@a.cl,Female,1.1.1.1,Arica\n2,Luis,Soto,luis@b.cl,Male,2.2.2.2,Lota\n"
          "3,Berta,\"Paz, de la\",berta@a.cl,Female,3.3.3.3,Ovalle\n4,Ada,Lagos,ada@c.cl,Female,4.4.4.4,Aysén\n")


def _reference(path):
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        row["id"] = int(row["id"])
    return rows


def _names(agents, gender, n):
    return sorted(f"{a['first_name']} {a['last_name']}" for a in [a for a in agents if a["gender"] == gender][:n])


def _sample_file(tmp):
    path = pathlib.Path(tmp) / "muestra.csv"
    path.write_text(SAMPLE, encoding="utf-8")
    return path


# ---------------------------------------------------------------- P0
def p0(ns):
    def prediction(ns):
        need(ns, "my_prediction", int)

    def records(ns):
        assert need(ns, "n_records", int) == 1000, f"`n_records` vale {ns['n_records']} y debería valer 1000 (sin el encabezado)"

    notes = []
    if isinstance(ns.get("my_prediction"), int) and not isinstance(ns.get("my_prediction"), bool):
        notes.append(f"Predijiste {ns['my_prediction']} campos; cada registro tiene 7: id, first_name, last_name, "
                     "email, gender, ip_address y city.")
    run("P0 · Ejecutar", [("Registraste tu predicción", prediction), ("`n_records` cuenta los registros sin el encabezado", records)], ns, notes)


# ---------------------------------------------------------------- P1
def p1(ns):
    def real(ns):
        got = function(ns, "load_agents")(ns["DATA"] / "agentes.csv")
        expected = _reference(ns["DATA"] / "agentes.csv")
        assert isinstance(got, list) and len(got) == 1000, "`load_agents` debería devolver una lista de 1000 agentes"
        assert got[0] == expected[0], f"el primer agente es {got[0]!r} y debería ser {expected[0]!r}"
        assert all(isinstance(a["id"], int) for a in got), "todos los `id` deben quedar como enteros"

    def sample(ns):
        with tempfile.TemporaryDirectory() as tmp:
            got = function(ns, "load_agents")(_sample_file(tmp))
            expected = _reference(_sample_file(tmp))
        assert got == expected, "con un archivo de prueba (que trae una coma dentro de comillas) el resultado no coincide"

    run("P1 · Completar", [("Carga los 1000 agentes con el id como entero", real),
                           ("Funciona con otro archivo, incluida una coma entre comillas", sample)], ns)


# ---------------------------------------------------------------- P2
def p2(ns):
    agents = _reference(ns["DATA"] / "agentes.csv") if "DATA" in ns else []

    def emails(ns):
        fn = function(ns, "first_emails")
        expect(fn, (agents,), [a["email"] for a in agents[:20]])
        expect(fn, (agents, 3), [a["email"] for a in agents[:3]])

    def names(ns):
        fn = function(ns, "full_names")
        got = fn(agents)
        assert got and got[0] == "Alvera Jepp" and len(got) == 20, "los 20 nombres deberían partir con 'Alvera Jepp', como en la misión original"
        expect(fn, (agents,), _names(agents, "Female", 20))
        expect(fn, (agents, "Male", 5), _names(agents, "Male", 5))

    def counts(ns):
        fn = function(ns, "count_by")
        expect(fn, (agents, "gender"), {"Male": 486, "Female": 514})
        small = [{"city": "Arica"}, {"city": "Lota"}, {"city": "Arica"}]
        expect(fn, (small, "city"), {"Arica": 2, "Lota": 1})

    run("P2 · Modificar", [("`first_emails` entrega los primeros correos", emails),
                           ("`full_names` encuentra y ordena los nombres pedidos", names),
                           ("`count_by` cuenta por cualquier columna", counts)], ns)


# ---------------------------------------------------------------- P3
def p3(ns):
    agents = _reference(ns["DATA"] / "agentes.csv") if "DATA" in ns else []

    def check_report(fn, gender, n):
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "informe.csv"
            path.write_text("basura que debe desaparecer\n", encoding="utf-8")
            count = fn(agents, path, gender, n)
            with open(path, encoding="utf-8", newline="") as f:
                reader = csv.DictReader(f)
                header, rows = reader.fieldnames, list(reader)
        expected = _names(agents, gender, n)
        assert header == ["id", "full_name", "email", "city"], f"el encabezado es {header} y debería ser ['id', 'full_name', 'email', 'city']"
        assert count == len(expected), f"`write_report` devolvió {count!r} y debería devolver {len(expected)}"
        assert [r["full_name"] for r in rows] == expected, f"con gender={gender!r} y n={n}, las filas no son las esperadas o no están ordenadas"
        by_name = {f"{a['first_name']} {a['last_name']}": a for a in agents}
        for row in rows:
            agent = by_name[row["full_name"]]
            assert (int(row["id"]), row["email"], row["city"]) == (agent["id"], agent["email"], agent["city"]), \
                f"los datos de {row['full_name']} no coinciden con el archivo original"

    def default(ns):
        check_report(function(ns, "write_report"), "Female", 20)

    def other(ns):
        check_report(function(ns, "write_report"), "Male", 7)

    def delivered(ns):
        path = pathlib.Path.cwd() / "informe_agentes.csv"
        assert path.exists(), "no encuentro `informe_agentes.csv` en la carpeta del notebook: ejecuta la última línea de la celda"

    run("P3 · Construir", [("El informe por defecto es correcto (y reemplaza un archivo anterior)", default),
                           ("También con otro género y otra cantidad", other),
                           ("Generaste `informe_agentes.csv` para entregarlo", delivered), ("Escribiste al menos dos pruebas propias y pasan", own_tests)], ns)
