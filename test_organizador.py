import pytest

from organizador import organizar


@pytest.mark.parametrize("nome,grupo", [("A.JPG", "Imagens"), ("b.pdf", "Documentos"),
                                         ("sem-extensao", "Outros")])
def test_previa_e_execucao(tmp_path, nome, grupo):
    arquivo = tmp_path / nome
    arquivo.write_text("teste")
    destino = tmp_path / grupo / nome
    assert list(organizar(tmp_path)) == [("prévia", arquivo, destino)]
    assert list(tmp_path.iterdir()) == [arquivo]
    assert list(organizar(tmp_path, True)) == [("movido", arquivo, destino)]
    assert destino.read_text() == "teste"
    assert not list(organizar(tmp_path, True))


def test_conflito(tmp_path):
    (tmp_path / "Documentos").mkdir()
    destino = tmp_path / "Documentos/a.pdf"
    destino.write_text("original")
    origem = tmp_path / "a.pdf"
    origem.write_text("novo")
    assert list(organizar(tmp_path, True))[0][0] == "conflito"
    assert destino.read_text() == "original"
    assert origem.read_text() == "novo"


def test_ignora_incompletos(tmp_path):
    (tmp_path / "a.part").touch()
    (tmp_path / "b.crdownload").touch()
    assert not list(organizar(tmp_path, True))


def test_conflito_nao_interrompe(tmp_path):
    (tmp_path / "Documentos").mkdir()
    (tmp_path / "Documentos/a.pdf").touch()
    for nome in [ "a.pdf", "b.png"]:
        (tmp_path / nome).touch()
    estados = [r[0] for r in organizar(tmp_path, True)]
    assert estados == ["conflito", "movido"]


def test_categoria_bloqueada(tmp_path):
    (tmp_path / "Documentos").touch()
    (tmp_path / "a.pdf").touch()
    assert [r[0] for r in organizar(tmp_path, True)] == ["erro", "erro"]
    assert (tmp_path / "a.pdf").exists()
