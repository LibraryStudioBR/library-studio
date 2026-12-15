#!/usr/bin/env python3
"""Salva dados publicos da API do GitHub em um arquivo JSON.

Uso:
    python salvar-github-json.py
    python salvar-github-json.py LibraryStudioBR library-studio

O arquivo criado se chama: dados-github.json
Nao coloque senha nem token dentro deste codigo.
Se um dia precisar de dados privados, use a variavel de ambiente GITHUB_TOKEN.
"""

import json
import os
import sys
import urllib.request

dono = sys.argv[1] if len(sys.argv) > 1 else "LibraryStudioBR"
repositorio = sys.argv[2] if len(sys.argv) > 2 else "library-studio"

url = f"https://api.github.com/repos/{dono}/{repositorio}"

cabecalhos = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
    "User-Agent": "Library-Studio",
}

token = os.environ.get("GITHUB_TOKEN")
if token:
    cabecalhos["Authorization"] = f"Bearer {token}"

pedido = urllib.request.Request(url, headers=cabecalhos)

with urllib.request.urlopen(pedido) as resposta:
    dados = json.loads(resposta.read().decode("utf-8"))

with open("dados-github.json", "w", encoding="utf-8") as arquivo:
    json.dump(dados, arquivo, ensure_ascii=False, indent=2)

print("Salvo: dados-github.json")
