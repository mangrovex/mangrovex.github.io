#!/usr/bin/env python3
"""Genera el catálogo desde GitHub. Privados: solo nombre y descripción."""
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
USER = os.environ.get("GH_USER", "mangrovex")
TOKEN = os.environ.get("GH_PAT", "").strip()


def fetch_repos():
    if not TOKEN:
        raise RuntimeError("Falta GH_PAT: no se reemplaza el catálogo con datos incompletos.")
    result, page = [], 1
    while True:
        url = f"https://api.github.com/user/repos?affiliation=owner&visibility=all&per_page=100&page={page}"
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28", "User-Agent": f"{USER}-portfolio-sync",
            "Authorization": f"Bearer {TOKEN}"})
        with urllib.request.urlopen(req, timeout=30) as response:
            batch = json.load(response)
        result.extend(r for r in batch if r["owner"]["login"].lower() == USER.lower())
        if len(batch) < 100:
            return result
        page += 1


def main():
    cfg = yaml.safe_load((ROOT / "data/projects.yml").read_text(encoding="utf-8"))
    icons = cfg.get("project_icons", {})
    cards = {c["repos"][0]: c for c in cfg.get("cards", [])
             if len(c.get("repos", [])) == 1 and not c.get("hide_repository")
             and c.get("visibility") != "private"}
    allowed = cfg.get("private_allowlist")
    if not isinstance(allowed, list) or any(not isinstance(n, str) or not n.strip() for n in allowed):
        raise ValueError("private_allowlist debe ser una lista explícita de nombres no vacíos.")
    allowed = {n.casefold() for n in allowed}
    fetched = fetch_repos()
    visible = {repo["name"].casefold() for repo in fetched}
    missing = sorted(name for name in allowed if name not in visible)
    if missing:
        raise RuntimeError(
            "Repositorios autorizados no encontrados o sin acceso: " + ", ".join(missing)
            + ". Revisa el alcance de GH_PAT y la lista; no se modificó el catálogo."
        )
    repos = [repo for repo in fetched
             if not repo["private"] or repo["name"].casefold() in allowed]
    projects = []
    for card in cfg.get("cards", []):
        if card.get("hide_repository") and card.get("links"):
            projects.append({"name": card["name"], "code": card.get("code", ""), "vis": "public",
                "desc": card.get("description", ""), "icon_url": "cognira/assets/exec-5e0298ae-1bd3-470e-8f2d-5cc70344effb.png",
                "st": card.get("status", "wip"), "cat": card.get("categories", []), "featured": True,
                "bullets": card.get("bullets", []), "tags": card.get("tags", []), "links": card["links"]})
    for repo in repos:
        name = repo["name"]
        if repo["private"]:
            description = repo.get("description") or cfg.get("private_descriptions", {}).get(name, "")
            projects.append({"name": name, "desc": description, "vis": "private"})
            continue
        card = cards.get(name, {})
        links = [{"label": "Repositorio", "url": repo["html_url"]}] + card.get("links", [])
        projects.append({"name": card.get("name", name), "code": f"{USER}/{name}", "vis": "public",
            "repo_name": name, "desc": card.get("description") or repo.get("description") or "",
            "icon_url": icons.get(name, ""), "st": card.get("status", "arch" if repo["archived"] else "repo"),
            "cat": card.get("categories", []), "featured": bool(card.get("featured")),
            "bullets": card.get("bullets", []), "tags": card.get("tags") or ([repo["language"]] if repo.get("language") else []),
            "links": links, "pushed_at": repo.get("pushed_at"), "stars": repo.get("stargazers_count", 0)})
    out = {"generated_at": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat(),
           "source": "api-privada", "projects": projects,
           "counts": {"active": len(repos),
                      "public": sum(not r["private"] for r in repos), "private": sum(r["private"] for r in repos)}}
    dest = ROOT / "data/projects.json"
    if dest.exists():
        old = json.loads(dest.read_text(encoding="utf-8"))
        old.pop("generated_at", None)
        compare = dict(out)
        compare.pop("generated_at")
        if old == compare:
            print("Sin cambios en los proyectos.")
            return
    dest.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Catálogo actualizado: {len(repos)} repositorios, {len(projects)} tarjetas.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"No se actualizó el catálogo: {type(exc).__name__}: {exc}", file=sys.stderr)
        sys.exit(1)
