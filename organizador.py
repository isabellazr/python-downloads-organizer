from pathlib import Path
import shutil

from categorias import CATEGORIAS


def organizar(pasta: Path, aplicar: bool = False):
    """Produz um resultado por arquivo, sem percorrer subpastas."""
    for origem in sorted(pasta.iterdir()):
        try:
            if origem.is_symlink() or not origem.is_file():
                continue
            if origem.name.lower().endswith((".part", ".crdownload", ".tmp")):
                continue
            if origem.name in set(CATEGORIAS.values()) | {"Outros"}:
                yield "erro", origem, "Nome reservado para categoria"
                continue
            categoria = CATEGORIAS.get(origem.suffix.lower(), "Outros")
            diretorio = pasta / categoria
            destino = diretorio / origem.name
            if diretorio.is_symlink() or (diretorio.exists() and not diretorio.is_dir()):
                yield "erro", origem, destino
            elif destino.exists() or destino.is_symlink():
                yield "conflito", origem, destino
            elif aplicar:
                diretorio.mkdir(exist_ok=True)
                shutil.move(str(origem), str(diretorio))
                yield "movido", origem, destino
            else:
                yield "prévia", origem, destino
        except OSError as erro:
            yield "erro", origem, str(erro)
