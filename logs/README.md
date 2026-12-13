# Triagem de falhas de autenticação em Python

Quais contas merecem revisão? O script identifica três ou mais falhas em até cinco minutos por conta. A janela acompanha cada evento. O limite é didático. Todos os dados são fictícios.

## Como reproduzir

Com Python 3.10 ou superior, abra o terminal nesta pasta e execute

```sh
python triagem.py
python -m unittest -v
```

## Relatório de triagem

A conta ana atingiu três falhas entre 08h00 e 08h05 UTC, em 1º de dezembro de 2026. Houve um sucesso às 08h06. A conta bia registrou duas falhas espaçadas por seis minutos.

**Decisão** — revisar o acesso de ana. Uma senha digitada incorretamente pode explicar a sequência. Antes de concluir que houve um incidente, eu verificaria se o dispositivo era habitual e se houve confirmação do segundo fator.

## Limitações e próximos testes

O programa pressupõe horários UTC no formato da amostra e um evento por linha. Duplicatas podem gerar falsos positivos. Exibe apenas o primeiro alerta por conta. O sucesso posterior foi observado manualmente.

Para evoluir o projeto, adicione um identificador de evento, teste a remoção de duplicatas e registre como isso muda o resultado. Depois automatize a identificação de sucesso nos dez minutos seguintes ao alerta.

Base de estudo criada com auxílio de IA. Use apenas dados sintéticos no repositório.
