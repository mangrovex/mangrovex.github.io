#!/usr/bin/env python3
"""Informar de alcances clásicos sin imprimir la credencial."""
import os
import urllib.request


def main():
    token = os.environ.get("GH_PAT", "").strip()
    if not token:
        raise RuntimeError("Falta GH_PAT")
    request = urllib.request.Request("https://api.github.com/user", headers={
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "User-Agent": "mangrovex-portfolio-scope-check",
        "X-GitHub-Api-Version": "2022-11-28",
    })
    with urllib.request.urlopen(request, timeout=30) as response:
        scopes = response.headers.get("X-OAuth-Scopes")
    if scopes is None:
        print("GitHub no devolvió alcances clásicos; revisa los permisos del token en su configuración.")
    else:
        print("Alcances clásicos reportados por GitHub:", scopes or "ninguno")
        if any(scope.strip() in {"repo", "admin:org", "delete_repo", "workflow"} for scope in scopes.split(",")):
            print("Aviso: el token tiene permisos más amplios de los necesarios para el catálogo.")


if __name__ == "__main__":
    main()
