EMPRESTIMO = {"usuario_id": "aluno-1", "data_emprestimo": "2026-06-01", "data_devolucao": "2026-06-15"}


def test_cadastrar_e_listar_livro(client, livro):
    assert livro["disponivel"] is True
    livros = client.get("/livros").json()
    assert [l["titulo"] for l in livros] == ["Dom Casmurro"]


def test_livro_inexistente_devolve_404(client):
    assert client.get("/livros/999").status_code == 404


def test_emprestimo_deixa_livro_indisponivel(client, livro):
    resposta = client.post("/emprestimos", json={**EMPRESTIMO, "livro_id": livro["id"]})
    assert resposta.status_code == 200
    assert client.get(f"/livros/{livro['id']}").json()["disponivel"] is False


def test_nao_empresta_livro_ja_emprestado(client, livro):
    client.post("/emprestimos", json={**EMPRESTIMO, "livro_id": livro["id"]})
    segunda = client.post("/emprestimos", json={**EMPRESTIMO, "usuario_id": "aluno-2", "livro_id": livro["id"]})
    assert segunda.status_code == 400


def test_nao_empresta_livro_inexistente(client):
    assert client.post("/emprestimos", json={**EMPRESTIMO, "livro_id": 999}).status_code == 400


def test_devolucao_libera_o_livro(client, livro):
    emprestimo = client.post("/emprestimos", json={**EMPRESTIMO, "livro_id": livro["id"]}).json()
    resposta = client.put(f"/emprestimos/{emprestimo['id']}/devolver")
    assert resposta.status_code == 200
    assert resposta.json()["devolvido"] is True
    assert client.get(f"/livros/{livro['id']}").json()["disponivel"] is True


def test_nao_devolve_duas_vezes(client, livro):
    emprestimo = client.post("/emprestimos", json={**EMPRESTIMO, "livro_id": livro["id"]}).json()
    client.put(f"/emprestimos/{emprestimo['id']}/devolver")
    assert client.put(f"/emprestimos/{emprestimo['id']}/devolver").status_code == 400


def test_lista_emprestimos_do_usuario(client, livro):
    client.post("/emprestimos", json={**EMPRESTIMO, "livro_id": livro["id"]})
    assert len(client.get("/emprestimos/aluno-1").json()) == 1
    assert client.get("/emprestimos/outro-aluno").json() == []


def test_deletar_livro(client, livro):
    assert client.delete(f"/livros/{livro['id']}").status_code == 200
    assert client.get(f"/livros/{livro['id']}").status_code == 404
