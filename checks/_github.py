"""Shared helpers for the GitHub notebooks (02 and 03): read public data of the student's repositories.

© 2026 Andrés Leiva-Araos. Código bajo licencia MIT (ver LICENSE-CODE).
"""
import base64
import re

from checks import _core

PREFIX = re.compile(r"^(feat|fix|docs|chore|test)(\([^)]*\))?!?: \S")


def repo(user, name):
    data = _core.gh_get(f"/repos/{user}/{name}")
    assert data is not None, f"no encuentro github.com/{user}/{name}: revisa el usuario, el nombre y que sea público"
    return data


def commits(user, name):
    return _core.gh_get(f"/repos/{user}/{name}/commits?per_page=100") or []


def text(user, name, path, ref=None):
    """Content of a file in the repository, or None if it does not exist."""
    query = f"?ref={ref}" if ref else ""
    data = _core.gh_get(f"/repos/{user}/{name}/contents/{path}{query}")
    if not data or "content" not in data:
        return None
    return base64.b64decode(data["content"]).decode("utf-8", errors="replace")


def message(commit):
    return commit["commit"]["message"].split("\n")[0]


def filled(ns, name, required=()):
    """A string variable with the student's commands: no blanks left and the required commands present."""
    value = _core.need(ns, name, str)
    assert "____" not in value, f"todavía quedan espacios `____` en `{name}`"
    assert value.strip(), f"`{name}` está vacío: anota los comandos que usaste"
    missing = [c for c in required if c not in value]
    assert not missing, f"en `{name}` no aparece{'n' if len(missing) > 1 else ''}: {', '.join(missing)}"
