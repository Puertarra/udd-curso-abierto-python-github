"""Publish the solutions whose date has arrived, following .github/calendario_soluciones.csv.

Each column ciclo_N is one run of the course. The current cycle is the latest one that has
started; only its notebooks whose date has arrived stay in soluciones/, so when a new cycle
starts the folder is emptied and refilled at the same pace. Earlier releases remain in the
Git history: this paces the course, it does not hide anything.

Usage: python publicar_soluciones.py <solutions_source_dir> <public_repo_dir> [YYYY-MM-DD]

© 2026 Andrés Leiva-Araos. Código bajo licencia MIT (ver LICENSE-CODE).
"""
import csv
import datetime as dt
import shutil
import sys
from pathlib import Path


def due(calendar, today):
    with open(calendar, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    cycles = [c for c in rows[0] if c.startswith("ciclo_")]
    starts = {c: min(dt.date.fromisoformat(r[c]) for r in rows) for c in cycles}
    started = [c for c in cycles if starts[c] <= today]
    if not started:
        return set()
    current = max(started, key=starts.get)
    return {r["notebook"] for r in rows if dt.date.fromisoformat(r[current]) <= today}


def main(source, repo, today):
    target = repo / "soluciones"
    target.mkdir(exist_ok=True)
    wanted = due(repo / ".github" / "calendario_soluciones.csv", today)
    for path in target.glob("*_solucion.ipynb"):
        if path.name[:2] not in wanted:
            path.unlink()
            print("retirada", path.name)
    for path in sorted(source.glob("*_solucion.ipynb")):
        if path.name[:2] in wanted and not (target / path.name).exists():
            shutil.copy(path, target / path.name)
            print("publicada", path.name)


if __name__ == "__main__":
    today = dt.date.fromisoformat(sys.argv[3]) if len(sys.argv) > 3 else dt.datetime.now(dt.timezone(dt.timedelta(hours=-3))).date()
    main(Path(sys.argv[1]), Path(sys.argv[2]), today)
