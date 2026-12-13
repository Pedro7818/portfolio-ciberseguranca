import csv
from collections import defaultdict, deque
from datetime import datetime, timedelta
from pathlib import Path


def analisar(eventos):
    """Retorna o primeiro alerta de cada conta, com horários em UTC."""
    filas = defaultdict(deque)
    alertas = {}
    for evento in sorted(eventos, key=lambda e: e["hora"]):
        if evento["resultado"] != "falha":
            continue
        conta = evento["conta"]
        agora = datetime.fromisoformat(evento["hora"])
        fila = filas[conta]
        while fila and agora - fila[0] > timedelta(minutes=5):
            fila.popleft()
        fila.append(agora)
        if len(fila) >= 3:
            alertas.setdefault(conta, evento["hora"])
    return alertas


if __name__ == "__main__":
    with Path(__file__).with_name("eventos.csv").open() as arquivo:
        for conta, hora in analisar(csv.DictReader(arquivo)).items():
            print(hora, conta, "revisar falhas de acesso")
