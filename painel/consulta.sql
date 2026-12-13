CREATE TABLE casos(id INTEGER PRIMARY KEY, categoria TEXT, minutos_resolucao INTEGER);
INSERT INTO casos VALUES (1,'Identidade',NULL),(2,'Identidade',20),(3,'Endpoint',40),(4,'Identidade',NULL),(5,'Endpoint',10);
SELECT categoria, count(*) AS total, count(*)-count(minutos_resolucao) AS abertos,
       round(avg(minutos_resolucao),1) AS media_min
FROM casos GROUP BY categoria ORDER BY abertos DESC, categoria;
