import csv
import subprocess
import sys
from pathlib import Path

base = Path(__file__).resolve().parent


def teste(pasta, args, esperado, codigo=0):
    resultado = subprocess.run([sys.executable, "-X", "utf8", *args], cwd=base/pasta,
                               capture_output=True, text=True, encoding="utf8")
    if resultado.returncode != codigo or esperado not in resultado.stdout + resultado.stderr:
        raise RuntimeError(resultado)
    print("OK", pasta, args[0])


teste("logs", ["-m", "unittest"], "OK")
teste("logs", ["triagem.py"], "08:05:00 ana")
teste("integridade", ["verificar_hash.py", "original.txt", "copia.txt"], "alterado", 1)
teste("integridade", ["verificar_hash.py", "original.txt", "original.txt"], "Idênticos")
teste("monitoramento", ["fila.py"], "11 arquivos Alteração de configuração\n9 portal")
teste("acessos", ["revisao.py"], "bia Financeiro conta inativa\nleo Administradores sem aprovação")
teste("painel", ["painel.py"], "")
assert "2 de 3 em aberto" in (base/"painel/painel.html").read_text(encoding="utf8")
with (base/"riscos/registro.csv").open(encoding="utf8") as arquivo:
    assert [int(r["probabilidade"])*int(r["impacto"]) for r in csv.DictReader(arquivo)] == [20,12,6]
print("OK riscos")
