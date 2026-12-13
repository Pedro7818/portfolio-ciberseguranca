from pathlib import Path
import sqlite3

sql = Path(__file__).with_name("consulta.sql").read_text()
db = sqlite3.connect(":memory:")
dados, consulta = sql.split("SELECT", 1)
db.executescript(dados)
linhas = db.execute("SELECT" + consulta).fetchall()
html = """<!doctype html><html lang="pt-BR"><meta charset="utf-8">
<title>Fila SOC</title><style>body{background:#102334;color:white;font:18px system-ui;margin:8%}
article{padding:24px;background:#19384b;margin:16px 0;border-radius:12px}
meter{width:100%;height:28px}b{color:#75ead4}</style>
<h1>Fila de incidentes</h1><p>Simulação • Tempo médio apenas dos casos encerrados</p>"""
for categoria, total, abertos, media in linhas:
    html += f"""<article><b>{categoria}</b> · {abertos} de {total} em aberto
    <meter value="{abertos}" max="{total}"></meter>Resolução média de {media} min</article>"""
Path(__file__).with_name("painel.html").write_text(html + "</html>", encoding="utf8")
