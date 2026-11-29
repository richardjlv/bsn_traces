# Campanhas de trace e cobertura do SA-BSN

Atualização de 29/11: [campanhas de 28/11 e validação complementar do paciente](diagnosticos/validacao_2026-11-28/LEIA-ME.txt). ROS1: três rodadas com 246 PASS e 1 XFAIL em 247 casos internos cada. ROS2: 452 PASS, 3 FAIL, 7 SKIP e 10 XFAIL em 472 casos; cobertura de produção de 86,56% das linhas e 75,79% dos ramos. O PASS de BDD17 não demonstra aumento efetivo da taxa. As campanhas históricas abaixo permanecem preservadas.

[Revisão temporal BSN-P03 em ROS 1 e ROS 2](diagnosticos/bsn_p03_2026-11-12/README.md): dois cenários aprovados por versão após correções exclusivas dos testes; tentativas anteriores preservadas e limites da medição explicitados.

[Integração dos quatro casos B7 à suíte ROS 1](diagnosticos/b7_suite_ros1_2026-11-02/README.md): 15 testes de configuração aprovados e quatro reprovações na cópia com o defeito reintroduzido, em execução direta com gtest.

Atualização: [revalidação das três features com falhas históricas](diagnosticos/revalidacao_features_2026-11-02/README.md), com dez aprovações e uma falha esperada nas reexecuções selecionadas. Os totais históricos abaixo permanecem vinculados às campanhas originais.

Este repositório preserva evidências de execução das features BDD da validação da migração ROS 1--ROS 2. Cada diretório em `campanhas_traces/` é imutável: contém o manifesto, hashes, fontes arquivadas, configuração, resultados JUnit, logs compactados e o trace de eventos dos cenários.

## Reversões ROS 1 de 30/10

A [campanha de sensibilidade](reversoes_ros1/2026-10-30/README.md) preserva sete rodadas com 27 lançamentos e 156 casos internos por rodada. As duas referências tiveram 154 PASS e dois XFAIL. As variantes retiram uma correção por vez; as falhas são analisadas no relatório, sem confundir conclusão da coleta com aprovação. O arquivo integral de evidências tem aproximadamente 16 MB.

## ROS 1: campanhas por feature de 26/10

O [índice ROS 1](INDICE_FEATURES_ROS1.md) reúne as oito features com trace, XML e cobertura: **49 PASS e dois XFAIL**. As nove campanhas incluem uma repetição do injetor. O índice documenta a correção do recorte dos totais JSON do LLVM e a execução do cenário positivo de estado de saúde.

## Índice consolidado

O [índice por feature](INDICE_FEATURES.md) reúne oito campanhas ROS 2 com traces e cobertura, os resultados internos e os limites por propriedade. A seleção inicial de 25/10 contém 38 PASS, dez XFAIL e três FAIL; coleta concluída não significa aprovação funcional. As tentativas anteriores permanecem preservadas.

## Leitura de uma campanha

Em `<campanha>/<feature>/`:

- `trace.jsonl`: eventos de início e término de cenários e passos, além dos resultados do pytest;
- `internal_junit/*.xml`: resultado individual de cada cenário;
- `execution.log.gz`: saída integral da execução;
- `outer.xml`: resultado do invólucro `launch_testing`;
- `coverage_production.xml` e `coverage_production.json`: cobertura do recorte de produção, quando a coleta a habilitou;
- `manifest.json`: comandos, versões, hashes, totais e limitações da campanha.

## Situação inicial deste acervo

As campanhas de 22/10/2026 com `check_bsn`, `knowledge_repo`, `target_system`, `data_persistance`, `health_status`, `injector` e `bsn_p03` foram executadas com `coverage_enabled: false`, para reduzir o consumo de armazenamento durante a coleta de traces. Elas preservam os traces e resultados por feature, mas **não devem ser usadas como evidência de cobertura**.

As campanhas históricas `ros2_20261022T181912Z_lo_2z9we` (`managing_system`) e `ros2_20261022T182336Z_la6kiyl4` (`check_bsn`) incluem cobertura por feature. Seus manifestos registram as divergências de cenário daquela rodada; cobertura e aprovação funcional devem ser interpretadas separadamente.

As próximas coletas devem usar `ferramentas_traces/coletar_ros2.py` sem `--without-coverage`, executando uma feature por vez e publicando a campanha antes de liberar espaço local.

## Cobertura geral

As campanhas gerais ROS 1 (`bsn2`) e ROS 2 (`bsn_ros2`) estão em [cobertura_geral](cobertura_geral/README.md), com arquivos integrais compactados, inventários SHA-256 e relatórios para consulta. As campanhas por feature foram executadas separadamente, cada uma com inicialização e encerramento próprios.

## Diagnósticos posteriores

- [23/10/2026 — cenário temporal de managing_system](diagnosticos/managing_system_2026-10-23/README.md): reexecução após alteração da ordem dos cenários; aprovação do executor externo, sem nova cobertura nem resultados individuais preservados.

- [23/10/2026 — isolamento dos cenários de adaptação](diagnosticos/managing_system_isolado_2026-10-23/README.md): temporal aprovado sozinho e após recuperação em pilha nova; execução completa com 8 PASS, 2 XFAIL e 1 timeout no estímulo de registro, corrigido e aprovado em reexecução individual. XML internos, traces e cobertura preservados.

Atualização de 24/10: a validação completa de `managing_system` permanece pendente. A última tentativa terminou por timeout com 2 PASS, 2 XFAIL e 6 FAIL de topologia. Consulte o [diagnóstico completo](diagnosticos/managing_system_isolado_2026-10-23/README.md), incluindo as correções ainda sem validação ROS.

Atualização de 25/10: [revalidação completa de managing_system](diagnosticos/managing_system_2026-10-25/README.md) concluída com **9 PASS e 2 XFAIL**, 11 casos rastreados e cobertura de 74,90% das linhas e 58,33% dos ramos. Tentativas anteriores permanecem preservadas.
