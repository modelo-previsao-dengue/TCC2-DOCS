# PRD: Revisão Completa do TCC2 — Template, Conteúdo e Pipeline v4 com INMET Corrigido

## Introduction

A monografia do TCC2 (DengueCast) passou por uma revisão detalhada (`monografia/REVISAO_TCC2.md`, branch `docs/revisao-tcc2`) que identificou **desatualizações** (texto ainda descreve a v3, mas a v4 já existe), **inconsistências** (números conflitantes, nomes A/B/C ambíguos, citações sem fonte), e **repetições** (mesmo tema explicado 3-8 vezes). Além disso, o orientador enviou um novo template LaTeX (`modelo-latex.zip`, estilo `ft1unb`) com preferências específicas: citação numérica, sem páginas em branco, fonte Times e cores da UnB.

A decisão foi **Opção B**: manter o `abntex2` atual mas adaptá-lo às preferências do orientador. Paralelamente, **todo o INMET bronze precisa ser reprocessado de zero**: a verificação no código e nos dados revelou que os 24 anos existentes (2000-2026, exceto 2009/2020/2022 ausentes) têm mapeamento posicional errado — `umidade_inst_pct` contém ponto de orvalho (média 16,8°C em vez de ~70%), `temp_min > temp_max` em 99,7% dos registros, e `vento_rajada_ms` contém direção do vento em graus (média 157,7°). O extrator corrigido (`inmet_extract_standardize.py`, função `map_column()` linha 89) já mapeia por nome de cabeçalho, mas **nunca foi re-executado** sobre os dados. Além disso, os ZIPs brutos do INMET **não existem localmente** — todos os 27 anos (2000-2026) precisam ser baixados do portal BDMEP. O INMET gold apresenta inconsistência adicional: contém dados de 2009 e 2020 sem bronze/silver correspondente — provável artefato de processamento parcial anterior. Após a correção completa do INMET, a v4 deve ser re-executada e todo o conteúdo da monografia atualizado com os novos números.

Este PRD cobre **tudo**: adaptação do template, correção do INMET, re-execução da v4, atualização do conteúdo (seções do Pedro e do Thiago), e artefatos finais.

## Goals

- Adaptar o template abntex2 às preferências do orientador (citação numérica [num], oneside, Times, cores UnB) sem migrar de classe
- Corrigir os dados do INMET: baixar TODOS os 27 ZIPs (2000-2026) do BDMEP, reprocessar o bronze inteiro com o extrator corrigido (mapeamento por nome de cabeçalho), e regenerar silver → gold
- Re-executar a pipeline v4 completa (scripts 40-55) com os dados INMET corrigidos
- Atualizar todas as seções da monografia conforme a REVISAO_TCC2.md
- Eliminar as inconsistências numeradas (#1 a #10)
- Reduzir as repetições identificadas (8 temas)
- Gerar figuras e relatórios atualizados da v4
- Atualizar RASTREABILIDADE.md, notebooks do Kaggle e HuggingFace
- Compilar o PDF final sem warnings relevantes

## User Stories

### Fase 1: Template LaTeX

#### US-001: Trocar citação de autor-data para numérica
**Descrição:** Como autor, quero que as citações usem o formato numérico [1] em vez de (Autor, ano) para atender à preferência do orientador.

**Acceptance Criteria:**
- [ ] Em `fixos/pacotes.tex`, trocar `\usepackage[alf]{abntex2cite}` por `\usepackage[num]{abntex2cite}`
- [ ] Verificar que `\citeonline{}` (6 ocorrências nos `editaveis/`) continua funcionando — no modo `[num]`, `\citeonline` produz "Autor [N]" em vez de "[N]", o que pode ser desejável em frases como "conforme Fulano [3]"
- [ ] Compilar sem erros de citação; todas as 55+ referências `\cite{}` resolvem corretamente
- [ ] As referências bibliográficas no final aparecem numeradas, não por ordem alfabética de autor

#### US-002: Remover páginas em branco (oneside)
**Descrição:** Como autor, quero que o PDF não tenha páginas em branco entre capítulos, pois será lido em tela, não impresso frente-verso.

**Acceptance Criteria:**
- [ ] Em `tcc.tex`, trocar `twoside` por `oneside` nas opções do `\documentclass`
- [ ] Remover `openright` (que força capítulos a começarem em página ímpar)
- [ ] Compilar e verificar que não há páginas em branco entre capítulos
- [ ] Sumário, listas de figuras/tabelas continuam corretos

#### US-003: Trocar fonte para Times New Roman
**Descrição:** Como autor, quero que o texto use Times New Roman conforme o template do orientador.

**Acceptance Criteria:**
- [ ] Adicionar `\usepackage{mathptmx}` (ou `\usepackage{times}` + `\usepackage{helvet}` para sans-serif) em `fixos/pacotes.tex`
- [ ] Verificar que fórmulas matemáticas (R², log, etc.) renderizam corretamente com a nova fonte
- [ ] O PDF usa Times no corpo do texto

#### US-004: Ajustar cores e visual para padrão UnB
**Descrição:** Como autor, quero que as cores do documento sigam o padrão UnB, não o padrão FGA customizado.

**Acceptance Criteria:**
- [ ] Verificar `fixos/customizacoes.sty` — se define cores FGA específicas, ajustar para o verde/azul institucional da UnB ou remover customizações que conflitem
- [ ] A capa mantém o layout abntex2 mas com cores corretas
- [ ] Compilar e verificar visualmente que cabeçalhos, links e capa usam cores adequadas

#### US-005: Preencher dados da banca e defesa
**Descrição:** Como autor, quero que a folha de rosto contenha a data da defesa e os nomes da banca.

**Acceptance Criteria:**
- [ ] Em `editaveis/informacoes.tex` (linhas 18-21), substituir os textos de exemplo do template pelos dados reais da banca
- [ ] Data da defesa preenchida corretamente
- [ ] Se a banca ainda não foi definida, deixar marcador `\textbf{[A DEFINIR]}` em vermelho

---

### Fase 2: Correção do INMET e Re-execução da v4

#### US-010: Baixar TODOS os ZIPs do INMET e reprocessar o bronze inteiro
**Descrição:** Como pesquisador, preciso que TODOS os 27 anos (2000-2026) do INMET bronze sejam reprocessados com o extrator corrigido, porque os dados existentes têm mapeamento posicional errado (não apenas os 3 anos ausentes).

**Contexto técnico (verificado no código e nos dados):**
- O bronze atual foi gerado com mapeamento posicional (coluna N = variável X), mas os CSVs do INMET mudaram de formato ao longo dos anos
- Evidência: `umidade_inst_pct` tem média 16,8°C (é ponto de orvalho, não umidade); `temp_min > temp_max` em 99,7% dos registros; `vento_rajada_ms` tem média 157,7° (é direção do vento em graus)
- O extrator corrigido (`scripts/inmet_extract_standardize.py`, função `map_column()` na linha 89) mapeia por nome de cabeçalho, mas nunca foi re-executado
- Os ZIPs brutos do INMET NÃO existem localmente — todos precisam ser baixados
- O gold tem dados de 2009 e 2020 sem bronze/silver correspondente (inconsistência a ser investigada)

**Acceptance Criteria:**
- [ ] Baixar os ZIPs anuais de `https://portal.inmet.gov.br/uploads/dadoshistoricos/{year}.zip` para TODOS os 27 anos (2000-2026)
- [ ] Apagar o bronze existente (dados com mapeamento errado)
- [ ] Executar `scripts/inmet_extract_standardize.py` para todos os 27 anos
- [ ] Verificar que `data/inmet/bronze/hourly/` contém 27 pastas `year=XXXX` contíguas (2000-2026)
- [ ] Validação física do bronze: `umidade_inst_pct` em faixa 30-100%, `temp_min < temp_max`, `vento_rajada_ms` em faixa 0-30 m/s
- [ ] Investigar e documentar a inconsistência do gold (2009/2020 sem bronze/silver)

#### US-011: Regenerar INMET silver e gold a partir do bronze corrigido
**Descrição:** Como pesquisador, preciso que toda a camada silver e gold do INMET seja regenerada a partir do bronze reprocessado na US-010. A silver e gold atuais herdam o mapeamento errado do bronze e também estão incompletas.

**Pré-requisito:** US-010 concluída (bronze correto com 27 anos).

**Acceptance Criteria:**
- [ ] Apagar silver e gold existentes (contaminados pelo bronze errado)
- [ ] Executar `scripts/inmet_weekly_aggregate.py` para todos os anos 2000-2026 → gerar silver
- [ ] Executar `scripts/inmet_station_municipality.py` para remapear estações → associação estação-mesorregião
- [ ] Executar `scripts/inmet_municipal_features.py` para gerar gold → features climáticas por mesorregião
- [ ] Verificar que silver e gold contêm 27 anos contíguos (diferente do estado anterior: silver faltava 2009/2020/2022; gold tinha 2009/2020 fantasmas)
- [ ] Verificar com o relatório de cobertura (`coverage_report.csv`) — esperado melhora significativa com dados corretos + 3 anos recuperados
- [ ] Validar fisicamente: umidade relativa 30-100%, temp_min < temp_media < temp_max, vento_rajada 0-30 m/s, precipitação ≥ 0

#### US-012: Re-executar pipeline v4 completa com INMET corrigido
**Descrição:** Como pesquisador, preciso que todos os scripts 40-55 da v4 rodem sobre os dados INMET corrigidos para produzir modelos, relatórios e figuras atualizados.

**Acceptance Criteria:**
- [ ] Executar sequencialmente: `40_aggregate_sinan_full.py` → `41_aggregate_inmet_full.py` → `42_integrate_full.py` → `43_feature_eng_lags_v4.py` → `44_feature_eng_anomalias_v4.py` → `45_prepare_splits_v4.py` → `46_train_regression_v4.py` → `47_walkforward_v4.py` → `48_shap_importance_v4.py` → `49_optuna_tuning_v4.py` → `50_data_drift_analysis.py` → `51_learning_curve.py` → `52_compile_final_v4.py` → `53_generate_tcc_outputs.py` → `54_train_classification_v4.py` → `55_build_dashboard_v4.py`
- [ ] Todos os relatórios JSON em `data/model_ready_v4/` atualizados
- [ ] Modelos `.ubj` em `models/regression_v4/` e `models/classification_v4/` atualizados
- [ ] Dashboard regenerado em `dashboard/data/`

#### US-013: Upload dos dados corrigidos para HuggingFace
**Descrição:** Como pesquisador, preciso que os dados e modelos atualizados estejam no HuggingFace para manter a publicação sincronizada.

**Acceptance Criteria:**
- [ ] Executar `scripts/upload_data_to_hf.py --tudo`
- [ ] Verificar com `scripts/status_hf.py` que todos os arquivos foram atualizados
- [ ] Os dados INMET bronze agora incluem TODOS os 27 anos (2000-2026), reprocessados com mapeamento correto

#### US-014: Atualizar notebooks do Kaggle
**Descrição:** Como pesquisador, preciso que os 3 notebooks Kaggle reflitam os resultados da v4 com INMET corrigido.

**Acceptance Criteria:**
- [ ] `kaggle/v4_01_exploracao.ipynb`: atualizar números de cobertura INMET
- [ ] `kaggle/v4_02_treino.ipynb`: usar mesmos hiperparâmetros do pipeline v4 (`config/recorte.json`)
- [ ] `kaggle/v4_03_resultados.ipynb`: atualizar tabelas e figuras com novos resultados; corrigir resumo que diz "XGBoost supera baselines em todas as escalas" (falso para escala original); ajustar baseline sazonal (mesma semana do ano anterior, não semana anterior)
- [ ] Executar `scripts/publish_kaggle.py` para publicar

---

### Fase 3: Conteúdo — Seções do Pedro

#### US-020: Reescrever Metodologia — Desenho da v4
**Descrição:** Como autor, preciso atualizar a metodologia para descrever o experimento v4 em vez da v3.

**Acceptance Criteria:**
- [ ] `metodologia.tex:4` — trocar `rodar_v3.sh` por `rodar_v4.sh` (scripts 40-55)
- [ ] `metodologia.tex:80-94` — reescrever "Série de Modelagem e Divisão Temporal" com dados da v4:
  - Variante A (janela curta, 4 anos): treino 2019-2022, warm-up 2018
  - Variante B (série longa, 22 anos): treino 2001-2022, warm-up 2000
  - Variante C (série longa ponderada): idem B + sample_weight com decaimento exponencial (λ=0.1)
  - Tabela nova com linhas por variante, anos de treino, linhas, cobertura climática
- [ ] `metodologia.tex:120-126` — substituir A/B/C ambíguos por nomes descritivos:
  - Para conjuntos de atributos: "só SINAN", "SINAN + clima bruto", "SINAN + clima enriquecido"
  - Para janelas de treino: "janela curta", "série longa", "série longa ponderada"
- [ ] Cobertura climática de 90,1% (linha 51) atualizada com o valor da v4 corrigida
- [ ] O texto descreve as 3 variantes × 3 conjuntos de atributos = 9 combinações da v4

#### US-021: Adicionar Metodologia — Avaliação v4
**Descrição:** Como autor, preciso documentar os protocolos de avaliação adicionados na v4.

**Acceptance Criteria:**
- [ ] Nova subseção "Walk-forward expandido" — 4 janelas (treino até 2022→teste 2023, ..., até 2025→teste 2026)
- [ ] Nova subseção "Curva de aprendizado" — variação do desempenho conforme aumenta o treino
- [ ] Nova subseção "Otimização de hiperparâmetros (Optuna)" — Optuna testado, por que não adotado (resultado similar com HP fixos)
- [ ] Nova subseção "Análise de drift (PSI)" — Population Stability Index entre treino e teste
- [ ] Nova subseção "Classificação em 4 faixas de risco" — percentis 50/75/90, calculados só no treino

#### US-022: Resolver inconsistência #10 — `incluir_notificacoes_atual` ✅ RESOLVIDA
**Descrição:** Confirmar se a contagem de notificações da semana t está ou não nos atributos da v4.

**Resolução (verificada no código):**
- `notificacoes` da semana t **NÃO** está nos atributos da v4
- `45_prepare_splits_v4.py:97` exclui explicitamente: `all_features = [c for c in df.columns if c not in ID_COLS + [TARGET, CLASS_TARGET, "notificacoes"]]`
- `43_feature_eng_lags_v4.py:18` usa `LAGS = list(range(1, 9))`, ou seja, os lags começam em t-1 (não inclui t)
- O flag `"incluir_notificacoes_atual": true` em `config/recorte.json` é lido APENAS pelo script v3 `prepare_model_dataset.py`, não pelo código v4
- O texto de `metodologia.tex:103` que diz "sem a contagem da semana corrente" está **CORRETO**

**Acceptance Criteria:**
- [x] Verificação no código: `notificacoes` excluída em `45_prepare_splits_v4.py:97`; lags começam em t-1 (`43_feature_eng_lags_v4.py:18`)
- [ ] Atualizar `config/recorte.json`: adicionar nota esclarecendo que o flag `incluir_notificacoes_atual` é legado da v3 e ignorado pela v4
- [ ] Manter `metodologia.tex:103` como está (correto)
- [ ] Atualizar `resultados.tex:113`: a persistência usa notificações de t, o modelo não — isso explica parte da vantagem da persistência em escala original

#### US-023: Escrever Resultados da v4
**Descrição:** Como autor, preciso adicionar seções de resultados cobrindo os novos experimentos da v4.

**Acceptance Criteria:**
- [ ] Tabela principal: 9 combinações (3 janelas × 3 conjuntos de atributos) com R²_log, R², MAE, RMSE
- [ ] Seção "Curva de aprendizado": figura + discussão (mais dados melhora ou não?)
- [ ] Seção "Análise de drift (PSI)": tabela de PSI por período, discussão de estabilidade
- [ ] Seção "Optuna": resultados dos HP otimizados vs fixos, justificativa de não adoção
- [ ] Seção "Classificação v4": F1 macro e por classe para as 3 variantes
- [ ] Seção "SHAP v4": top-20 features, limiares climáticos atualizados com INMET corrigido
- [ ] Seção "Walk-forward v4": tabela R²_log por janela expandida
- [ ] Todos os números extraídos dos relatórios JSON em `data/model_ready_v4/`, nunca digitados manualmente

#### US-024: Gerar figuras da v4
**Descrição:** Como autor, preciso das figuras atualizadas para os resultados da v4.

**Nota técnica:** O script `53_generate_tcc_outputs.py` atualmente gera figuras em `../Overleaf/TCC2 Base FCTE UnB/figuras/resultados_v4/` e tabelas em `../Overleaf/TCC2 Base FCTE UnB/tabelas/`. Esse caminho precisa ser ajustado para apontar para `monografia/figuras/resultados/` no TCC2-DOCS (ou copiar as figuras após geração).

**Acceptance Criteria:**
- [ ] Ajustar o caminho de saída em `scripts/53_generate_tcc_outputs.py` para gerar figuras no TCC2-DOCS (ou criar script de cópia Overleaf → TCC2-DOCS)
- [ ] Executar `scripts/53_generate_tcc_outputs.py`
- [ ] Figuras salvas em `monografia/figuras/resultados/` no TCC2-DOCS
- [ ] Mínimo: fig_baselines_v4, fig_serie_nacional_v4, fig_shap_v4, fig_cobertura_inmet_v4, fig_walkforward_v4, fig_learning_curve, fig_drift_psi, fig_optuna
- [ ] Cada figura referenciada no LaTeX com `\includegraphics` e `\label`

#### US-025: Reescrever capítulo Sistema
**Descrição:** Como autor, preciso atualizar o capítulo de Sistema para refletir o estado atual do projeto (dashboard v4, HuggingFace, automação).

**Acceptance Criteria:**
- [ ] Seção "Dashboard DengueCast v4": Streamlit Cloud, funcionalidades (filtro UF/ano, série temporal, alertas, mapa, SHAP), URL de deploy
- [ ] Seção "Pipeline automatizado": GitHub Actions cron semanal (segunda 03h Brasília), fetch SINAN, upload HF; workflow_dispatch para re-treino completo
- [ ] Seção "Publicação de dados": HuggingFace dataset com ~4.400 arquivos, 4 GB; todas as camadas (bronze/silver/gold SINAN e INMET, model_ready_v4, modelos treinados)
- [ ] Seção "Notebooks reprodutíveis": 3 notebooks no Kaggle com exploração, treino e resultados
- [ ] Seção "API REST": manter descrição existente mas marcar como componente legado a ser adaptado para nível mesorregional
- [ ] Tabela de endpoints atualizada (`/predict/{mesorregiao}` em vez de `/{municipio}`, ou nota de que ainda usa municípios)

#### US-026: Atualizar cronograma
**Descrição:** Como autor, preciso incluir as atividades de outubro e novembro de 2026 no cronograma executado.

**Acceptance Criteria:**
- [ ] `cronograma.tex` — adicionar linhas na tabela:
  - Out. 2026: Experimento v4 (série longa, peso de recência, curva de aprendizado, drift/PSI, Optuna, classificação de risco)
  - Nov. 2026: Dashboard v4, publicação HuggingFace e Kaggle, automação semanal (GitHub Actions), correção INMET e re-execução v4, revisão da monografia
- [ ] Atualizar texto que diz "execução foi até setembro de 2026"

#### US-027: Atualizar conclusão — Limitações e trabalhos futuros (Pedro)
**Descrição:** Como autor, preciso atualizar as limitações e trabalhos futuros para refletir o que mudou com a v4.

**Acceptance Criteria:**
- [ ] `conclusao.tex:21` — "treino cobre quatro anos" → atualizar: variante A usa 4 anos, variante B usa 22 anos; a limitação agora é a instabilidade entre temporadas, não o tamanho do treino
- [ ] `conclusao.tex:26` — "hiperparâmetros fixos" → atualizar: Optuna foi testado na v4 e não foi adotado porque os resultados foram similares; a limitação real é que os HP não foram otimizados por variante
- [ ] `conclusao.tex:27` — "sistemas desatualizados" → REMOVER, pois o dashboard v4, HuggingFace e automação já foram implementados
- [ ] `conclusao.tex:38` — "automatizar atualização semanal" → REMOVER de trabalhos futuros, já implementado
- [ ] Adicionar trabalhos futuros técnicos: testar outras janelas de treino, otimizar HP por variante, explorar ensemble de variantes

#### US-028: Adicionar referencial — Séries longas e drift
**Descrição:** Como autor, preciso de uma subseção no referencial teórico sobre concept drift e séries temporais longas.

**Acceptance Criteria:**
- [ ] Nova subseção em `referencial_teorico.tex` sobre concept drift em séries epidemiológicas
- [ ] Citar literatura sobre: mudanças na prática de notificação ao longo do tempo, sorotipo circulante, imunidade populacional, urbanização
- [ ] Explicar PSI (Population Stability Index) como métrica de drift
- [ ] Justificar por que usar 22 anos de dados pode introduzir drift mas também captura mais eventos extremos
- [ ] Ao menos 3 referências bibliográficas novas no `.bib`

---

### Fase 4: Conteúdo — Seções do Thiago

#### US-030: Título, resumo e abstract
**Descrição:** Como autor, Thiago precisa trocar "municípios" por "mesorregiões" e reescrever com foco no momento do surto.

**Acceptance Criteria:**
- [ ] `informacoes.tex:6` — título atualizado: "mesorregiões" em vez de "municípios"
- [ ] Resumo reescrito: foco em prever o momento do surto, não o número absoluto de casos
- [ ] Abstract reescrito: mesma mensagem em inglês
- [ ] Números do resumo (R² 0,87, "cerca de metade", 39%) atualizados com valores da v4 corrigida
- [ ] Pergunta de pesquisa em `introducao.tex:118` reformulada para foco no momento

#### US-031: Reformular introdução
**Descrição:** Como autor, Thiago precisa reformular o problema e objetivos com foco no momento do surto.

**Acceptance Criteria:**
- [ ] Pergunta de pesquisa focada em prever o momento, não a magnitude
- [ ] Explicar o que é mesorregião e por que foi escolhida como unidade de análise
- [ ] Resumir a parte clínica de ~15 parágrafos para 3-4 com fonte
- [ ] Corrigir inconsistência #3: dados de 2019 atribuídos a artigo de 2014 → trocar fonte
- [ ] Corrigir inconsistência #7: números sem citação ("até 40%", "R$ 5 bilhões") → citar ou remover
- [ ] Corrigir inconsistência #8: analogia do clima → remover ou reescrever sem "umidade 70%"

#### US-032: Reestruturar referencial teórico
**Descrição:** Como autor, Thiago precisa fundir seções repetidas e adicionar novas subseções.

**Acceptance Criteria:**
- [ ] Fundir "Relação entre Variáveis Climáticas" (`:14-18`) com "Estudos Sobre Clima e Dengue no Brasil" (`:94-98`) — mesmas 3 citações
- [ ] Fundir as duas seções de "Defasagens" (`:20` e `:100-102`)
- [ ] Manter explicação técnica do XGBoost só na seção de gradient boosting (remover das outras 3 ocorrências)
- [ ] Nova subseção: por que é difícil prever o tamanho dos picos (bibliografia)
- [ ] Nova subseção: clima fraco no curto prazo e INMET como alternativa quando falta SINAN
- [ ] Corrigir inconsistência #4: "identificar defasagens ótimas" não está nos objetivos → remover ou alinhar
- [ ] Corrigir inconsistência #5: incubação "4 a 10 dias" vs "4 a 7 dias" → padronizar com fonte
- [ ] Corrigir inconsistência #9: frase incompleta em `:76`

#### US-033: Metodologia — Dados e hiperparâmetros (Thiago)
**Descrição:** Como autor, Thiago precisa justificar a agregação por mesorregião e documentar os hiperparâmetros.

**Acceptance Criteria:**
- [ ] Subseção justificando a escolha de mesorregião: 5.570 municípios × ~700 estações → mesorregião como compromisso
- [ ] Manter as correções do INMET documentadas na tabela de defeitos
- [ ] Nova tabela de hiperparâmetros: cada HP do XGBoost (max_depth=8, learning_rate=0.05, etc.) com coluna "O que faz" e "Por que esse valor"

#### US-034: Resultados — Baselines, clima, cegueira e DF (Thiago)
**Descrição:** Como autor, Thiago precisa atualizar os resultados com foco na comparação momento × tamanho.

**Acceptance Criteria:**
- [ ] Comparação baselines reescrita com foco: XGBoost prevê o momento, persistência prevê a magnitude
- [ ] Corrigir inconsistência #1: DF "313.317 casos em 2024" vs "256 mil notificações no teste" → explicar diferença (residência vs notificação, período) ou corrigir
- [ ] Corrigir inconsistência #2: magnitude de 2024 aparece de 4 formas → padronizar em "notificações" ou "casos prováveis" com uma definição
- [ ] Corrigir inconsistência #6: cegueira de dados com atraso de 4 semanas sem clima (R² 0,868) acima do cenário completo (0,859) → investigar e explicar (possível efeito de regularização/overfitting reduzido)
- [ ] Seção do DF atualizada com números da v4

#### US-035: Conclusão — Contribuições e limitações (Thiago)
**Descrição:** Como autor, Thiago precisa redigir as contribuições e limitações gerais.

**Acceptance Criteria:**
- [ ] Contribuições: pipeline nacional, documentação de defeitos, avaliação com baselines, quantificação do clima
- [ ] Limitações atualizadas conforme a v4

---

### Fase 5: Redução de Repetições

#### US-040: Eliminar repetições do texto
**Descrição:** Como autores, precisamos reduzir as 9 repetições identificadas na revisão.

**Acceptance Criteria:**
- [ ] Erro de mapeamento INMET e "umidade 15,7": detalhar só na metodologia; nos outros 7 lugares, menção breve de uma frase
- [ ] Defasagens clima-casos: fundir em uma seção no referencial
- [ ] Clima e dengue no Brasil: fundir em uma seção
- [ ] Explicação do XGBoost: manter só na seção de gradient boosting
- [ ] "Árvores não extrapolam" e treino em log: explicar no referencial, retomar só nos resultados
- [ ] "Persistência como referência forte": reduzir na introdução
- [ ] "Cegueira otimista": manter na metodologia e limitações, remover da terceira ocorrência
- [ ] "Alertas da regressão": manter nos resultados e conclusão
- [ ] Descrição clínica da dengue: de ~15 parágrafos para 3-4

---

### Fase 6: Fechamento

#### US-050: Atualizar RASTREABILIDADE.md
**Descrição:** Como autor, preciso que a rastreabilidade aponte para os relatórios da v4 corrigida.

**Acceptance Criteria:**
- [ ] Cada número da monografia tem uma entrada na tabela apontando para o relatório JSON que o produziu
- [ ] Commit do MODELO-PREVISAO atualizado (não mais `07eb3e3`)
- [ ] Referências a `rodar_v3.sh` trocadas por scripts 40-55 da v4

#### US-051: Compilação final e PR
**Descrição:** Como autor, preciso que o PDF compile sem erros e que as mudanças sejam entregues em um PR.

**Acceptance Criteria:**
- [ ] `latexmk` compila sem erros
- [ ] Warnings de `undefined reference` e `citation undefined` = 0
- [ ] PDF revisado visualmente: sem tabelas cortadas, figuras posicionadas, índice correto
- [ ] PR criado na branch `docs/revisao-tcc2` com as mudanças

## Functional Requirements

- **FR-1:** O `\documentclass` deve usar `oneside` em vez de `twoside`, e não incluir `openright`
- **FR-2:** O pacote `abntex2cite` deve ser carregado com opção `[num]` em vez de `[alf]`
- **FR-3:** A fonte do corpo de texto deve ser Times New Roman via `\usepackage{mathptmx}` ou equivalente
- **FR-4:** Os dados INMET bronze devem ser REPROCESSADOS DO ZERO com o extrator corrigido para todos os 27 anos contíguos (2000 a 2026). O bronze existente (mapeamento posicional errado) deve ser apagado antes
- **FR-5:** As variáveis climáticas no INMET silver devem ter nomes mapeados por cabeçalho, não por posição; umidade relativa em faixas de 30-100%, temp_min < temp_media < temp_max. Silver e gold também devem ser regenerados do zero
- **FR-13:** O flag `incluir_notificacoes_atual` em `recorte.json` deve ter nota explicativa de que é legado v3 e ignorado pela v4
- **FR-6:** A pipeline v4 (scripts 40-55) deve executar sem erros sobre os dados corrigidos
- **FR-7:** Os relatórios JSON da v4 devem ser a fonte única de todos os números na monografia
- **FR-8:** O upload para HuggingFace deve incluir os dados INMET corrigidos e modelos retreinados
- **FR-9:** Os notebooks do Kaggle devem usar os mesmos hiperparâmetros de `config/recorte.json`
- **FR-10:** A nomenclatura A/B/C deve ser substituída por nomes descritivos em todo o texto (janelas: "curta"/"longa"/"longa ponderada"; atributos: "só SINAN"/"clima bruto"/"clima enriquecido")
- **FR-11:** O capítulo Sistema deve descrever o dashboard v4 em Streamlit Cloud, o fluxo automatizado no GitHub Actions e a publicação no HuggingFace
- **FR-12:** O cronograma deve cobrir até novembro de 2026

## Non-Goals (Out of Scope)

- **Não migrar de classe.** Manter `abntex2`; não mudar para `book` com `ft1unb.sty`.
- **Não mudar o encoding.** Manter UTF-8; não converter para latin1.
- **Não adicionar novos experimentos.** O escopo é reprocessar a v4 existente com dados corrigidos, não criar variante D ou testar novos modelos.
- **Não implementar a API mesorregional.** A API REST é marcada como legado; adaptá-la é trabalho futuro.
- **Não trocar o Overleaf.** Se o projeto também está no Overleaf, manter sincronizado, mas o repositório Git é o source of truth.
- **Não reescrever seções do outro autor.** Pedro edita só as dele; Thiago edita só as dele. Nas seções compartilhadas, cada um fica com subseções separadas.

## Technical Considerations

- **Ordem de execução obrigatória:** INMET corrigido → v4 re-executada → figuras geradas → números extraídos → texto atualizado → compilação. As seções de conteúdo não-numéricas (referencial drift, sistema, cronograma) podem ser escritas em paralelo.
- **Tempo estimado da pipeline v4:** ~2-4 horas localmente (treino XGBoost × 9 combinações + walk-forward + Optuna + SHAP + classificação). Não cabe no runner gratuito do GitHub Actions.
- **INMET raw ZIPs:** TODOS os 27 anos (2000-2026) precisam ser baixados do portal INMET BDMEP (`portal.inmet.gov.br/uploads/dadoshistoricos/{year}.zip`), não apenas 3. Os ZIPs não existem localmente. Tamanho estimado: ~50-100 MB por ano, ~2 GB total. Esses ZIPs podem não estar disponíveis permanentemente.
- **INMET bronze contaminado:** o bronze existente (24 anos) tem mapeamento posicional errado e DEVE ser apagado antes do reprocessamento, não apenas complementado. Isso invalida toda a cadeia bronze → silver → gold → v4.
- **INMET gold inconsistente:** o gold contém dados de 2009 e 2020 sem bronze/silver correspondente — provável artefato de processamento parcial anterior. Investigar antes de apagar.
- **Script 53 e Overleaf:** `53_generate_tcc_outputs.py` gera figuras em `../Overleaf/TCC2 Base FCTE UnB/`, não no TCC2-DOCS. O caminho de saída precisa ser ajustado ou as figuras copiadas.
- **Divisão INMET com Thiago:** a REVISAO_TCC2.md diz "Thiago reprocessa INMET 2000-2017, Pedro 2018-2026", mas como TODO o bronze está errado, a divisão por anos é arbitrária — o reprocessamento é idêntico para qualquer ano (baixar ZIP + rodar extrator).
- **Compatibilidade abntex2cite [num]:** o comando `\citeonline{}` continua existindo no modo numérico, mas produz "Autor [N]" em vez de "[N]". Verificar se os 6 usos de `\citeonline` ficam naturais.
- **Figuras:** o script `53_generate_tcc_outputs.py` gera figuras para a monografia. Verificar se as figuras existentes em `monografia/figuras/resultados/` são substituídas ou se novas são geradas com nomes `_v4`.
- **Compilação:** o projeto usa `latexmk` com MiKTeX. Verificar que `mathptmx` está instalado no ambiente local.
- **Rastreabilidade:** cada número do texto deve apontar para um campo específico de um relatório JSON. O script `53_generate_tcc_outputs.py` pode gerar um `fatos_derivados.json` consolidado.

## Success Metrics

- PDF compila sem erros e com 0 warnings de referência
- Nenhuma menção a "municípios" no título, resumo, abstract ou pergunta de pesquisa (exceto quando se refere ao nível municipal de dados brutos)
- Nenhuma ocorrência de A/B/C ambígua (A=atributo e A=janela no mesmo contexto)
- As 10 inconsistências da revisão resolvidas e documentadas
- As 9 repetições reduzidas (cada tema aparece em no máximo 2 seções)
- INMET bronze reprocessado do zero com 27 anos contíguos (2000-2026), validação física passando (umidade 30-100%, temp_min < temp_max)
- Cobertura climática reportada no texto coincide com o valor em `41_inmet_meso_report.json`
- Todos os números do texto rastreáveis a relatórios JSON via RASTREABILIDADE.md
- Dados corrigidos no HuggingFace e notebooks atualizados no Kaggle

## Open Questions

1. **Banca:** os nomes e data da defesa já foram definidos? Se não, a US-005 fica com placeholder.
2. **INMET ZIPs (27 anos):** os ZIPs de TODOS os anos (2000-2026) estão disponíveis no portal BDMEP? Testar com um ano antes de baixar todos. Se algum ano não estiver disponível, precisamos de alternativa (contato direto INMET ou dados via API).
3. **Optuna resultados:** o Optuna já rodou na v4 anterior (antes da correção INMET)? Se sim, os resultados provavelmente não mudam muito com a correção — confirmar ou re-rodar.
4. ~~**`incluir_notificacoes_atual`**~~ **RESOLVIDA:** `notificacoes` da semana t NÃO é feature na v4 — excluída em `45_prepare_splits_v4.py:97`. O flag no `recorte.json` é legado v3. O texto da metodologia está correto. Ver US-022.
5. **Overleaf:** o Thiago mantém uma cópia no Overleaf? Se sim, como sincronizar as mudanças? Quem faz o merge final? O script 53 gera figuras para `../Overleaf/` — esse caminho precisa ser resolvido.
6. **Confirmação do orientador:** vocês vão mostrar o template adaptado (Opção B) ao orientador antes de escrever todo o conteúdo, ou seguem direto?
7. **Gold INMET fantasma:** o gold contém dados de 2009 e 2020 sem bronze/silver correspondente. Investigar origem antes de apagar — pode ter sido gerado por outra fonte ou processamento manual.
