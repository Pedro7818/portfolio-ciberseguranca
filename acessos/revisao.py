import csv
from pathlib import Path

with Path(__file__).with_name("grupos.csv").open(encoding="utf8") as arquivo:
    for linha in csv.DictReader(arquivo):
        motivos = []
        if linha["ativa"] == "nao":
            motivos.append("conta inativa")
        if linha["aprovado"] == "nao":
            motivos.append("sem aprovação")
        if motivos:
            print(linha["conta"], linha["grupo"], ", ".join(motivos))
