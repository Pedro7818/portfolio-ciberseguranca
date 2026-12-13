import hashlib
from pathlib import Path
import sys


def digest(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as arquivo:
        for bloco in iter(lambda: arquivo.read(65536), b""):
            h.update(bloco)
    return h.hexdigest()


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Uso: python verificar_hash.py original copia")
    igual = digest(sys.argv[1]) == digest(sys.argv[2])
    print("Idênticos" if igual else "Conteúdo alterado")
    sys.exit(0 if igual else 1)
