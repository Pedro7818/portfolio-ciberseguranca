import json
from pathlib import Path

alertas = json.loads(Path(__file__).with_name("alertas.json").read_text(encoding="utf8"))
for item in sorted(alertas, key=lambda a: a["rule"]["level"], reverse=True):
    regra = item["rule"]
    if regra["level"] >= 9:
        print(regra["level"], item["agent"]["name"], regra["description"])
