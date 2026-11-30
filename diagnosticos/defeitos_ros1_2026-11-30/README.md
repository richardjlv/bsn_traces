# Validação individual das correções ROS 1 — 30/11/2026

Evidências originais de execuções na VM ROS Melodic, copiadas de `src/validacoes-defeitos`. Os XMLs, logs, commits e patches disponíveis foram preservados sem alteração. Não inclui os workspaces e binários. Estas execuções validam cada correção individualmente; não comprovam a integração de todas elas.

| PR | Correção | Com correção | Controle sem correção |
|---|---|---|---|
| [#32](https://github.com/lesunb/bsn/pull/32) | Encerramento por sinais | [Resultados](validacao_sinais_5TCCmqvG/results.log) · [XMLs](validacao_sinais_5TCCmqvG/xml) | [Resultados](validacao_sinais_sem_correcao_VRmhDq8F/results.log) · [XMLs](validacao_sinais_sem_correcao_VRmhDq8F/xml) |
| [#33](https://github.com/lesunb/bsn/pull/33) | Loop do Engine | [Resultados](validacao_engine_loop_L9xxaSHO/results.log) · [XMLs](validacao_engine_loop_L9xxaSHO/xml) | [Resultados](validacao_engine_sem_correcao_GK8ZDPvf/results.log) · [XMLs](validacao_engine_sem_correcao_GK8ZDPvf/xml) |
| [#34](https://github.com/lesunb/bsn/pull/34) | Retorno do Engine | [Resultados](validacao_engine_retorno_6r5oiueE/results.log) · [XMLs](validacao_engine_retorno_6r5oiueE/xml) | [Resultados](validacao_retorno_sem_correcao_OHMvsubo/results.log) · [XMLs](validacao_retorno_sem_correcao_OHMvsubo/xml) |
| [#35](https://github.com/lesunb/bsn/pull/35) | Inicialização de cycles | [Resultados](validacao_cycles_5PJ75Vjs/results.log) · [XMLs](validacao_cycles_5PJ75Vjs/xml) | [Resultados](validacao_cycles_sem_correcao_kJjXMQRi/results.log) · [XMLs](validacao_cycles_sem_correcao_kJjXMQRi/xml) |
| [#36](https://github.com/lesunb/bsn/pull/36) | Falha de inicialização | [Resultados](validacao_inicializacao_XSKdQ9l7/results.log) · [XMLs](validacao_inicializacao_XSKdQ9l7/xml) | [Resultados](validacao_inicializacao_sem_correcao_fHhVgL5a/results.log) · [XMLs](validacao_inicializacao_sem_correcao_fHhVgL5a/xml) |
| [#37](https://github.com/lesunb/bsn/pull/37) | Classificação de risco | [Resultados](validacao_classificacao_wbq860XE/results.log) · [XMLs](validacao_classificacao_wbq860XE/xml) | [Resultados](validacao_classificacao_sem_correcao_7lStsmBC/results.log) · [XMLs](validacao_classificacao_sem_correcao_7lStsmBC/xml) |
| [#38](https://github.com/lesunb/bsn/pull/38) | Margem do Controller | [Resultados](validacao_margem_OdF9qUcA/results.log) · [XMLs](validacao_margem_OdF9qUcA/xml) | [Resultados](validacao_margem_sem_correcao_zUREnPsg/results.log) · [XMLs](validacao_margem_sem_correcao_zUREnPsg/xml) |

Todas as execuções finais com correção passaram. Os controles negativos falharam nos testes relacionados aos defeitos. O resumo do catkin pode contar casos GTest duas vezes; consulte os elementos `testcase` para os casos individuais.

No controle do retorno ausente, o sanitizador encerrou o processo antes de gerar o XML interno do GTest: o XML do rostest registra a ausência do resultado e `tests.log` contém o diagnóstico de execução sem retorno.

Também foram preservadas a execução inicial da suíte (`validacao_ros1_Nz8WUKYl`) e as tentativas intermediárias do loop e da inicialização que falharam. Elas não substituem as execuções finais da tabela.
