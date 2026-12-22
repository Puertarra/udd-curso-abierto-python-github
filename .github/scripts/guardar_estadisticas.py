"""Save the repository traffic (GitHub keeps only 14 days) and public counters as CSV files.

Writes into the current folder, merging with what is already there:
vistas.csv and clones.csv (one row per day), contadores.csv (stars, forks, watchers per capture),
origenes.csv and contenido.csv (top 10 of each capture).
Needs the environment variables GITHUB_REPOSITORY and TRAFFIC_TOKEN (fine-grained token with
"Administration: read" on the repository).

© 2026 Andrés Leiva-Araos. Código bajo licencia MIT (ver LICENSE-CODE).
"""
import csv
import datetime as dt
import json
import os
import urllib.request
from pathlib import Path

REPO = os.environ["GITHUB_REPOSITORY"]
HEADERS = {"Accept": "application/vnd.github+json", "Authorization": f"Bearer {os.environ['TRAFFIC_TOKEN']}",
           "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "curso-abierto-estadisticas"}


def get(path):
    request = urllib.request.Request(f"https://api.github.com/repos/{REPO}{path}", headers=HEADERS)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def merge_daily(name, rows):
    """Keep one row per day; the newest capture wins."""
    path = Path(name)
    data = {}
    if path.exists():
        with open(path, encoding="utf-8", newline="") as f:
            data = {r["fecha"]: r for r in csv.DictReader(f)}
    for r in rows:
        data[r["timestamp"][:10]] = {"fecha": r["timestamp"][:10], "total": r["count"], "unicos": r["uniques"]}
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["fecha", "total", "unicos"])
        writer.writeheader()
        writer.writerows(sorted(data.values(), key=lambda r: r["fecha"]))


def append(name, fields, rows):
    path = Path(name)
    new = not path.exists()
    with open(path, "a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        if new:
            writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    today = dt.date.today().isoformat()
    merge_daily("vistas.csv", get("/traffic/views")["views"])
    merge_daily("clones.csv", get("/traffic/clones")["clones"])
    repo = get("")
    append("contadores.csv", ["fecha", "estrellas", "forks", "observadores", "issues_abiertos"],
           [{"fecha": today, "estrellas": repo["stargazers_count"], "forks": repo["forks_count"],
             "observadores": repo["subscribers_count"], "issues_abiertos": repo["open_issues_count"]}])
    append("origenes.csv", ["fecha", "origen", "total", "unicos"],
           [{"fecha": today, "origen": r["referrer"], "total": r["count"], "unicos": r["uniques"]} for r in get("/traffic/popular/referrers")])
    append("contenido.csv", ["fecha", "ruta", "total", "unicos"],
           [{"fecha": today, "ruta": r["path"], "total": r["count"], "unicos": r["uniques"]} for r in get("/traffic/popular/paths")])
    print("Estadísticas guardadas", today)
