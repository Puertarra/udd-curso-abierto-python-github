"""Self-checks for notebook 13 · Proyecto final 2: máquina Enigma.

© 2026 Andrés Leiva-Araos. Código bajo licencia MIT (ver LICENSE-CODE).
"""
import hashlib
import random

from checks._core import need, own_tests, run
from checks.check_08 import function

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
SECRET_SHA256 = "351f5cdb5f38512db76c3ccee6723be966f6dce12ba0584d7a32df915b519058"
SECRET = "GMYGSCOWABSIWVMONDXCVCNPGWDVOLRJSROUIFNGGHQPFDUZAOQLLLHLKTH"


# ---------------------------------------------------------------- P0
def p0(ns):
    def prediction(ns):
        need(ns, "my_prediction", int)

    def keyboard(ns):
        assert need(ns, "keyboard", list) == list(ALPHABET), "`keyboard` debe ser la lista de las 26 letras"

    def reflector(ns):
        got = need(ns, "reflector", list)
        assert got == need(ns, "rf", str).split(), "`reflector` debe ser `rf` separado en letras"
        assert len(got) == 26 and len(set(got)) == 13, "el reflector debe tener 26 posiciones y 13 letras distintas"

    notes = []
    if isinstance(ns.get("my_prediction"), int) and not isinstance(ns.get("my_prediction"), bool):
        notes.append(f"Predijiste {ns['my_prediction']}; el reflector tiene 13 letras distintas, cada una dos veces.")
    run("P0 · Ejecutar", [("Registraste tu predicción", prediction), ("`keyboard` tiene las 26 letras", keyboard),
                          ("`reflector` tiene sus 26 posiciones", reflector)], ns, notes)


# ---------------------------------------------------------------- P1
def p1(ns):
    def build(ns):
        rotor = function(ns, "build_rotor")(need(ns, "WIRING_RIGHT", str))
        assert isinstance(rotor, list) and len(rotor) == 26, "`build_rotor` debe devolver una lista de 26 pares"
        assert rotor[0] == ["A", "B"] and rotor[25] == ["Z", "O"], f"el primer y el último par son {rotor[0]} y {rotor[-1]}"
        assert [list(p) for p in rotor] == rotor, "cada par debe ser una lista [ordenada, cableada]"

    def turn(ns):
        rotor = function(ns, "build_rotor")(need(ns, "WIRING_LEFT", str))
        result = function(ns, "advance")(rotor, 3)
        assert result is None, "`advance` no debe devolver nada: modifica la misma lista"
        assert rotor[0] == ["D", "F"] and rotor[-1] == ["C", "M"], f"después de 3 pasos el rotor parte en {rotor[0]} y termina en {rotor[-1]}"
        function(ns, "advance")(rotor)
        assert rotor[0] == ["E", "L"], "con el valor por defecto, `advance` debe girar una posición"

    run("P1 · Completar", [("`build_rotor` arma los 26 pares", build), ("`advance` gira la misma lista", turn)], ns)


# ---------------------------------------------------------------- P2
def p2(ns):
    def positions(ns):
        left, middle, right = function(ns, "set_rotors")("MCK")
        assert (left[0], middle[0], right[0]) == (["M", "O"], ["C", "D"], ["K", "X"]), \
            f"con MCK los rotores parten en {left[0]}, {middle[0]} y {right[0]}"

    def fresh(ns):
        fn = function(ns, "set_rotors")
        first = fn("ZZZ")
        first[2].append(first[2].pop(0))
        again = fn("ZZZ")
        assert again[2][0] == ["Z", "O"], "una segunda llamada debe armar rotores nuevos, sin arrastrar giros anteriores"
        assert fn("mck")[0][0] == ["M", "O"], "`set_rotors` debe aceptar la clave en minúsculas"

    run("P2 · Modificar", [("Con la clave MCK los rotores quedan como en los planos", positions),
                           ("Cada llamada parte desde cero y acepta minúsculas", fresh)], ns)


# ---------------------------------------------------------------- P3
def p3(ns):
    def central(ns):
        fn = function(ns, "enigma")
        got = fn("ENIGMA REVEALED", "MCK")
        assert got == "QMJIDOMZWZJFJR", f"`enigma('ENIGMA REVEALED', 'MCK')` da {got!r} y debería dar 'QMJIDOMZWZJFJR'"
        assert fn("QMJIDOMZWZJFJR", "MCK") == "ENIGMAREVEALED", "al descifrar debería volver 'ENIGMAREVEALED'"

    def long_message(ns):
        got = function(ns, "enigma")("QUIENNECESITAAYUDACONLATAREADELAMAQUINAENIGMA", "MCK")
        assert got == "EJJPSZYNAIUAWJTALIXSCKVXLYMOLOSNSJJFQCDPIFMNL", "un mensaje largo, que hace girar el rotor medio, no da lo esperado"

    def properties(ns):
        fn, rng = function(ns, "enigma"), random.Random(2027)
        for _ in range(25):
            message = "".join(rng.choice(ALPHABET) for _ in range(rng.randint(1, 60)))
            key = "".join(rng.choice(ALPHABET) for _ in range(3))
            cipher = fn(message, key)
            assert fn(cipher, key) == message, f"con la clave {key}, descifrar lo cifrado no devuelve el mensaje"
            assert all(a != b for a, b in zip(message, cipher)), "una letra se cifró en sí misma: eso no debería pasar"
            assert fn(message, key) == cipher, "cifrar dos veces el mismo mensaje dio resultados distintos: ¿quedó estado de la llamada anterior?"

    def mission(ns):
        plain = function(ns, "enigma")(SECRET, "UDD")
        assert hashlib.sha256(plain.encode()).hexdigest() == SECRET_SHA256, "el mensaje final todavía no se descifra"

    notes = []
    try:
        plain = function(ns, "enigma")(SECRET, "UDD")
        if hashlib.sha256(plain.encode()).hexdigest() == SECRET_SHA256:
            notes.append(f"Misión cumplida, agente: {plain}")
    except Exception:  # the checks above already report what fails
        pass
    run("P3 · Construir", [("Pasa la prueba de la central", central), ("Hace girar bien el rotor medio en un mensaje largo", long_message),
                           ("Es simétrica, nunca cifra una letra en sí misma y no arrastra estado", properties),
                           ("Descifra el mensaje final", mission), ("Escribiste al menos dos pruebas propias y pasan", own_tests)], ns, notes)
