import os
import sys
from pathlib import Path

import pytest

# Cada execução dos testes usa um banco SQLite próprio, criado numa pasta temporária,
# para nunca mexer no library.db de desenvolvimento.
BACKEND = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND))


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path / 'teste.db'}")
    for modulo in ("main", "models", "database"):
        sys.modules.pop(modulo, None)
    from fastapi.testclient import TestClient
    import main

    with TestClient(main.app) as c:
        yield c


@pytest.fixture()
def livro(client):
    resposta = client.post("/livros", json={
        "titulo": "Dom Casmurro",
        "autor": "Machado de Assis",
        "descricao": "Romance",
        "imagem_url": "https://exemplo.com/capa.jpg",
    })
    assert resposta.status_code == 200
    return resposta.json()
