# Cibersegurança | Laboratórios de defesa

Seis exercícios com dados fictícios, preparados com auxílio de IA para praticar análise de evidências e decisões de segurança. Tudo roda localmente, sem credenciais ou serviços externos.

| Laboratório | Pergunta | Resultado da amostra |
| --- | --- | --- |
| [Triagem de logs](logs/) | Quais contas acumulam falhas em cinco minutos? | Ana às 08h05 |
| [Integridade](integridade/) | O conteúdo do arquivo mudou? | Uma alteração detectada |
| [Painel de incidentes](painel/) | Onde está a fila de atendimento? | Dois casos de identidade abertos |
| [Monitoramento](monitoramento/) | Qual alerta merece revisão primeiro? | Servidor de arquivos |
| [Riscos](riscos/) | Qual controle priorizar? | Recuperação de backups |
| [Acessos](acessos/) | Quais permissões precisam de revisão? | Dois desvios |

## Execução rápida

Na pasta deste README, com Python 3.10 ou superior, execute `python verificar.py`. Os testes usam a biblioteca padrão. Para reproduzir cada análise, entre na pasta correspondente e siga o README.

Os exercícios de monitoramento e acessos simulam dados de Wazuh e Microsoft Entra ID. Nenhuma infraestrutura foi implantada.
