"""Self-checks for notebook 03 · GitHub II: fork, rama y pull request.

They read the student's public fork through the GitHub API, so they need internet.

© 2026 Andrés Leiva-Araos. Código bajo licencia MIT (ver LICENSE-CODE).
"""
import re

from checks import _core
from checks import _github as gh
from checks._core import COURSE_REPO, need, run

CLOSING = re.compile(r"\b(close[sd]?|fix(e[sd])?|resolve[sd]?)\s+#(\d+)", re.I)


def _fork(ns):
    return need(ns, "github_user", str).strip(), need(ns, "fork_name", str).strip()


def _pulls(user, name, state="all"):
    return _core.gh_get(f"/repos/{user}/{name}/pulls?state={state}&per_page=100") or []


# ---------------------------------------------------------------- P0
def p0(ns):
    def user(ns):
        need(ns, "github_user", str)

    def is_fork(ns):
        data = gh.repo(*_fork(ns))
        assert data.get("fork"), "ese repositorio existe, pero no es un fork: créalo con el botón Fork del curso"
        parent = (data.get("parent") or {}).get("full_name")
        assert parent == COURSE_REPO, f"tu fork viene de {parent} y debería venir de {COURSE_REPO}"

    def prediction(ns):
        need(ns, "my_prediction", int)

    run("P0 · Ejecutar", [
        ("Escribiste tu usuario de GitHub", user),
        ("Tu fork del curso existe y viene del repositorio del curso", is_fork),
        ("Registraste tu predicción", prediction),
    ], ns, ["Después de `git remote add upstream ...`, `git remote -v` muestra dos remotos (origin y upstream), "
            "cada uno dos veces: una para fetch y otra para push."])


# ---------------------------------------------------------------- P1
def p1(ns):
    def commands(ns):
        gh.filled(ns, "commands_p1", ["git remote add upstream", "git push"])
        value = ns["commands_p1"]
        assert "git switch -c" in value or "git checkout -b" in value, "no aparece el comando que crea la rama"

    def branch(ns):
        user, name = _fork(ns)
        assert _core.gh_get(f"/repos/{user}/{name}/branches/avance"), "no encuentro la rama `avance` en tu fork: ¿hiciste `git push -u origin avance`?"

    def file_in_branch(ns):
        content = gh.text(*_fork(ns), "mi_avance.md", ref="avance")
        assert content and content.strip(), "no encuentro `mi_avance.md` con contenido en la rama `avance`"

    run("P1 · Completar", [
        ("Tus comandos están completos", commands),
        ("La rama `avance` está publicada en tu fork", branch),
        ("`mi_avance.md` está en la rama `avance`", file_in_branch),
    ], ns)


# ---------------------------------------------------------------- P2
def p2(ns):
    def merged_pr(ns):
        user, name = _fork(ns)
        ok = [p for p in _pulls(user, name, "closed")
              if p["head"]["ref"] == "avance" and p["base"]["ref"] == "main" and p.get("merged_at")]
        assert ok, "no encuentro en tu fork un pull request de `avance` a `main` ya fusionado (merged)"

    def file_in_main(ns):
        assert gh.text(*_fork(ns), "mi_avance.md"), "`mi_avance.md` todavía no está en `main` de tu fork"

    notes = []
    try:
        user = need(ns, "github_user", str).strip()
        upstream = [p for p in _pulls(*COURSE_REPO.split("/")) if p["user"]["login"].lower() == user.lower()]
        if upstream:
            notes.append(f"Abriste {len(upstream)} pull request en el repositorio del curso. Ciérralo sin fusionar: "
                         "los pull requests de práctica van dentro de tu fork.")
    except Exception:  # connection problems are already reported by the checks
        pass
    run("P2 · Modificar", [
        ("Fusionaste en tu fork un pull request de `avance` a `main`", merged_pr),
        ("`mi_avance.md` quedó en `main`", file_in_main),
    ], ns, notes)


# ---------------------------------------------------------------- P3
def p3(ns):
    def closed_issue(ns):
        user, name = _fork(ns)
        issues = [i for i in (_core.gh_get(f"/repos/{user}/{name}/issues?state=closed&per_page=100") or [])
                  if "pull_request" not in i]
        assert issues, "no encuentro un issue cerrado en tu fork: ¿activaste Issues en Settings y lo creaste?"

    def closing_pr(ns):
        user, name = _fork(ns)
        closed = {i["number"] for i in (_core.gh_get(f"/repos/{user}/{name}/issues?state=closed&per_page=100") or [])
                  if "pull_request" not in i}
        linked = [p for p in _pulls(user, name, "closed") if p.get("merged_at")
                  and any(int(m.group(3)) in closed for m in CLOSING.finditer(p.get("body") or ""))]
        assert linked, ("no encuentro un pull request fusionado cuya descripción diga `Closes #N` con el número "
                        "de un issue cerrado")

    def branch_named(ns):
        user, name = _fork(ns)
        heads = [p["head"]["ref"] for p in _pulls(user, name, "closed") if p.get("merged_at")]
        assert any(h.startswith("issue-") for h in heads), "la rama del pull request debe llamarse `issue-<número>`"

    run("P3 · Construir", [
        ("Hay un issue cerrado en tu fork", closed_issue),
        ("Un pull request fusionado lo cerró con `Closes #N`", closing_pr),
        ("La rama del pull request se llama `issue-<número>`", branch_named),
    ], ns)
