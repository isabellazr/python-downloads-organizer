import argparse
from pathlib import Path

from organizador import organizar


def main():
    parser = argparse.ArgumentParser(description="Organiza arquivos por extensão.")
    parser.add_argument("pasta", type=Path, help="Pasta de origem")
    parser.add_argument("--aplicar", action="store_true", help="Mover os arquivos")
    args = parser.parse_args()
    falhou = False
    try:
        for estado, origem, destino in organizar(args.pasta.expanduser(), args.aplicar):
            print(f"[{estado}] {origem.name} → {destino}")
            falhou |= estado in {"erro", "conflito"}
    except OSError as erro:
        parser.error(str(erro))
    return int(falhou)


if __name__ == "__main__":
    raise SystemExit(main())
