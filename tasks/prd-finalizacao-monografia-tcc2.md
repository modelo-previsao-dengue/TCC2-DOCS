# PRD: Finalização da Monografia do TCC 2

## Introdução

A revisão exaustiva de 16/11/2026 identificou **4 marcadores `[PENDENTE]`**, **3 marcadores `[A DEFINIR]`**, **uma tabela inteira com números pré-correção do INMET**, **uma seção de resultados que descreve a v3 em vez da v4**, **duas seções duplicadas** (SHAP e classificação) e **um erro factual na narrativa** (o texto diz que C é o melhor classificador, mas é B). Este PRD organiza todas as correções necessárias para a entrega ao orientador.

**Dados de referência:** MODELO-PREVISAO commit `a608385` (v4 com INMET corrigido) + script 57 (commit `15e2eb3`).

**Decisões adotadas (alinhadas com o usuário em 16/11):**
- **Optuna:** re-rodar com INMET corrigido (script 49).
- **Seções duplicadas v3/v4:** v4 como conteúdo principal; comparação antes/depois em apêndice.
- **Escopo:** inclui tarefas do Pedro (P1–P12), do Thiago (T1–T4) e conjuntas (J1–J2).
- **Acabamento:** entrega completa — números, repetições, português, formatação, bibliografia, PDF revisado.

## Objetivos

- Eliminar todos os `[PENDENTE]` e `[A DEFINIR]` (exceto banca, se ainda não definida).
- Corrigir **todos** os números que divergem dos relatórios JSON versionados.
- Unificar as seções duplicadas v3/v4 (v4 no corpo, v3 em apêndice).
- Regenerar tabelas e figuras com os dados pós-correção do INMET.
- Produzir um PDF compilável sem erros, sem warnings de referência, e sem inconsistências visíveis.

---

## Inventário Completo de Problemas

### Marcadores pendentes no texto

| # | Arquivo | Linha | Marcador |
|---|---------|-------|----------|
| 1 | `resultados.tex` | 162 | `[PENDENTE: os números desta seção ainda são da pipeline v3...]` |
| 2 | `resultados.tex` | 430 | `[PENDENTE: papel do clima na ausência de dados epidemiológicos recentes...]` |
| 3 | `conclusao.tex` | 10 | `[PENDENTE: papel do clima quando faltam dados epidemiológicos recentes...]` |
| 4 | `conclusao.tex` | 12 | `[PENDENTE: comparação dos alertas derivados da regressão...]` |
| 5 | `informacoes.tex` | 18 | `[A DEFINIR]` — data da aprovação |
| 6 | `informacoes.tex` | 19 | `[A DEFINIR — Membro 1]` |
| 7 | `informacoes.tex` | 20 | `[A DEFINIR — Membro 2]` |

### Números errados na classificação v4 (tab:v4_classificacao, linhas 387–395)

Todos os modelos que usam INMET estão com valores da rodada **anterior** à correção. Modelos "só SINAN" estão corretos (INMET não os afeta).

| Modelo | Campo | No texto | Correto (report 54) |
|--------|-------|----------|----------------------|
| A_inmet_bruto | F1 macro | 0,484 | **0,496** |
| A_inmet_bruto | AUC | 0,771 | **0,779** |
| A_inmet_bruto | Acurácia | 0,564 | **0,574** |
| A_inmet_bruto | F1 surto | 0,582 | **0,637** |
| A_inmet_enriq | F1 macro | 0,484 | **0,501** |
| A_inmet_enriq | AUC | 0,768 | **0,780** |
| A_inmet_enriq | Acurácia | 0,560 | **0,578** |
| A_inmet_enriq | F1 surto | 0,612 | **0,647** |
| B_inmet_bruto | F1 macro | 0,577 | **0,579** |
| B_inmet_bruto | AUC | 0,829 | **0,832** |
| B_inmet_bruto | Acurácia | 0,593 | **0,598** |
| B_inmet_bruto | F1 surto | 0,731 | **0,729** |
| B_inmet_enriq | F1 macro | 0,578 | **0,585** |
| B_inmet_enriq | AUC | 0,830 | **0,835** |
| B_inmet_enriq | Acurácia | 0,597 | **0,607** |
| B_inmet_enriq | F1 surto | 0,725 | **0,738** |
| C_inmet_bruto | F1 macro | 0,573 | **0,580** |
| C_inmet_bruto | AUC | 0,829 | **0,834** |
| C_inmet_bruto | Acurácia | 0,590 | **0,603** |
| C_inmet_bruto | F1 surto | 0,723 | **0,728** |
| C_inmet_enriq | F1 macro | 0,578 | **0,583** |
| C_inmet_enriq | AUC | 0,833 | **0,836** |
| C_inmet_enriq | Acurácia | 0,600 | **0,606** |
| C_inmet_enriq | F1 surto | 0,728 | **0,739** |

### Erro factual na narrativa da classificação

`resultados.tex:377` diz: *"A variante~C obteve o melhor F1~macro (0,578), praticamente empatada com a~B (0,578)"*

**Com números corretos, B (0,585) supera C (0,583).** A narrativa precisa ser invertida: B é o melhor, C praticamente empatada.

### Outros números errados

| Arquivo | Linha | No texto | Correto | Fonte |
|---------|-------|----------|---------|-------|
| `resultados.tex` | 4 | 16.988 mesorregião-semanas | **16.029** | report 57 `n_teste` |
| `resultados.tex` | 9 | 60.554 mesorregião-semanas, 2018 a 2026 | **188.512, 2000 a 2026** | metodologia.tex:88, report 42 |
| `resultados.tex` | 9 | cobertura 90,1% | **72,1%** | report 42 `cobertura_inmet_pct` |
| `resultados.tex` | 9 | mínima 80,0% (2026) | **83,8%** | report 42 `cobertura_por_ano.2026` |
| `resultados.tex` | 377 | F1 classes intermediárias "0,26 e 0,41" | **0,26 a 0,48** | B_enriq moderado=0,477 |
| `resultados.tex` | 408 | ganho F1 +0,094 | **+0,084** | 0,585 − 0,501 |
| `resultados.tex` | 408 | ganho AUC +0,061 | **+0,056** | 0,835 − 0,780 |
| `metodologia.tex` | 59 | cobertura 90,1%, faixa 80,0%–97,8% | **72,1%, faixa 1,9%–97,8%** | report 42 |
| `metodologia.tex` | 127 | baixo 52,9%, muito alto 12,1% | **Especificar split** | treino B: 51,9% / 9,8% |

### Tabela gerada desatualizada

`tabelas/tab_v4_classification.tex` tem números de uma rodada intermediária (B_inmet_enriq: F1=0,5778, AUC=0,8295). Não corresponde nem ao texto (0,578 / 0,830) nem ao report 54 atual (0,5846 / 0,8353). Precisa ser regenerada.

### Seções duplicadas no capítulo de resultados

| Seção v3 (a mover para apêndice) | Linhas | Seção v4 (mantida no corpo) | Linhas |
|-----------------------------------|--------|------------------------------|--------|
| "Classificação do Nível de Risco" | 228–250 | "Classificação em Quatro Faixas de Risco (v4)" | 374–408 |
| "Interpretação do Modelo" (SHAP) | 191–226 | "SHAP v4" | 410–422 |
| Blindness v3 (dentro de "Clima na Ausência...") | 159–189 | (não existe ainda — depende de T1) | — |

**Nota:** A seção v3 de classificação (linhas 228–250) usa "A/B/C" para **conjuntos de atributos**, enquanto a v4 usa "A/B/C" para **variantes de janela temporal**. O apêndice deve explicar essa diferença.

### Figuras: referenciadas vs. existentes

| Figura | Referenciada no texto | Diretório | Ação |
|--------|-----------------------|-----------|------|
| `fig_cobertura_inmet_ano.png` | Sim (l.14, v3) | `resultados/` | Substituir por `fig_v4_inmet_coverage.png` |
| `fig_baselines_vs_xgboost.png` | Sim (l.67) | `resultados/` | OK |
| `fig_serie_nacional_teste.png` | Sim (l.105) | `resultados/` | OK |
| `fig_v3_blindness_comparison.png` | Sim (l.184, v3) | `resultados/` | Mover para apêndice, substituir por fig v4 |
| `fig_v3_shap_beeswarm.png` | Sim (l.199, v3) | `resultados/` | Mover para apêndice |
| `fig_v3_regression_delta_mesorregiao.png` | **Não** | `resultados/` | Remover ou mover para apêndice |
| `fig_v4_delta_mesorregiao_B_vs_A.png` | Sim (l.154) | `resultados_v4/` | OK |
| `fig_v4_variante_comparison.png` | Sim (l.325) | `resultados_v4/` | OK |
| `fig_v4_learning_curve.png` | Sim (l.338) | `resultados_v4/` | OK |
| `fig_v4_data_drift_psi.png` | Sim (l.351) | `resultados_v4/` | OK |
| `fig_v4_walkforward.png` | Sim (l.369) | `resultados_v4/` | OK |
| `fig_v4_cls_f1_comparison.png` | Sim (l.403) | `resultados_v4/` | OK |
| `fig_v4_shap_comparison.png` | Sim (l.418) | `resultados_v4/` | OK |
| `fig_v4_inmet_coverage.png` | **Não** (deveria) | `resultados_v4/` | Incluir (substituir v3) |
| `fig_v4_confusion_matrix.png` | **Não** | `resultados_v4/` | Decidir: incluir na classificação ou remover |
| `fig_v4_gain_comparison.png` | **Não** | `resultados_v4/` | Decidir: incluir ou remover |
| `fig_v4_r2_by_year.png` | **Não** | `resultados_v4/` | Decidir: incluir ou remover |

### Tabelas .tex geradas (em `tabelas/`)

Nenhuma é atualmente usada via `\input{}` no texto — todas as tabelas no texto são inline. Recomendação: adotar `\input{tabelas/...}` para a tabela de classificação (fonte única de verdade) e manter as demais inline (são diferentes do formato gerado).

| Tabela | Usada via `\input`? | Ação |
|--------|---------------------|------|
| `tab_v4_classification.tex` | Não | Regenerar + adotar via `\input` OU deletar e corrigir inline |
| `tab_v4_regression_comparison.tex` | Não | Conferir se bate com tab:baselines inline; decidir |
| `tab_v4_r2_by_year.tex` | Não | Não usada; remover ou usar |
| `tab_v4_r2_by_flag.tex` | Não | Não usada; remover |
| `tab_v4_statistical_tests.tex` | Não | Não usada; remover |
| `tab_v4_walkforward.tex` | Não | Não usada; remover ou usar |

---

## Fase 1 — Correções Críticas de Números

> Bloqueia todas as fases seguintes. Deve ser feita antes de qualquer merge ou reorganização.

### US-001: Corrigir contagem de teste na abertura do capítulo 4

**Descrição:** Como leitor, quero que a abertura do capítulo use o número correto de linhas de teste.

**Acceptance Criteria:**
- [ ] `resultados.tex:4` — trocar "16.988" por "16.029"
- [ ] Na mesma linha, incluir a Seção de momento (`\ref{sec:res_momento}`) na lista de seções do parágrafo
- [ ] Conferir que o `\ref` resolve (label existe em `resultados.tex:115`)
- [ ] Conferir que `tab:baselines` fonte (linha 61) já diz "16.029" — **está correto**, verificar que continua consistente

**Arquivos:** `editaveis/resultados.tex`
**Ref:** P1

---

### US-002: Reescrever seção "Base de Modelagem" com números da v4

**Descrição:** Como leitor, quero que a seção 4.1 descreva a base de modelagem da v4, não a da v3.

**Acceptance Criteria:**
- [ ] `resultados.tex:9` — trocar "60.554 mesorregião-semanas, de 2018 a 2026" por "188.512 mesorregião-semanas, de 2000 a 2026" (fonte: `metodologia.tex:88`)
- [ ] Mesma linha — trocar "cobertura climática de 90,1%" por "72,1%" (fonte: report 42 `cobertura_inmet_pct`)
- [ ] `resultados.tex:9` — atualizar faixa de cobertura: de "97,4% e 97,8% ... 81,3% ... 80,0%" para a faixa completa 2000–2026. Dados do report 42:
  - 2000: 1,9% → 2007: 68,1% → 2008: 86,2% → 2019: 97,8% (máxima) → 2021: 81,3% → 2026: 83,8%
  - Sugestão de texto: "de 1,9% em 2000, quando a rede tinha poucas estações, a 97,8% em 2019; a partir de 2008 acima de 80%, com exceção de 2020 (89,3%) e 2021 (81,3%)"
- [ ] `resultados.tex:14` — trocar `figuras/resultados/fig_cobertura_inmet_ano.png` por `figuras/resultados_v4/fig_v4_inmet_coverage.png`; atualizar `\label` e `\caption` se necessário
- [ ] Tabela `tab:antes_depois` (linhas 21–38): move para o apêndice (ver US-010). Os "modelos A/C" são no sentido da v3 (conjuntos de atributos). No lugar, adicionar frase remetendo ao apêndice
- [ ] Parágrafo do experimento complementar (linha 40) permanece — é sobre a v3 por design

**Arquivos:** `editaveis/resultados.tex`, `editaveis/apendices.tex`
**Ref:** P2, report 42

---

### US-003: Atualizar tabela e texto da classificação v4

**Descrição:** Como leitor, quero que a classificação v4 reflita a rodada com INMET corrigido, com a narrativa factualmente correta (B é o melhor, não C).

**Acceptance Criteria:**
- [ ] `resultados.tex:387–395` — substituir os 24 valores errados na tabela `tab:v4_classificacao` pelos valores do report 54 (ver tabela "Números errados na classificação v4" acima). Os modelos só SINAN (linhas 387, 390, 393) estão corretos e não mudam
- [ ] `resultados.tex:377` — ERRO FACTUAL: diz "A variante~C obteve o melhor F1~macro (0,578), praticamente empatada com a~B (0,578)". Corrigir para: "A variante~B obteve o melhor F1~macro (0,585), praticamente empatada com a~C (0,583)"; ajustar A de 0,484 para 0,501
- [ ] `resultados.tex:377` — classes intermediárias: de "F1 entre 0,26 e 0,41" para "F1 entre 0,26 e 0,48" (B_enriq moderado = 0,477)
- [ ] `resultados.tex:377` — F1 surto: de "0,728 na variante~C e 0,725 na~B" para "0,739 na variante~C e 0,738 na~B"
- [ ] `resultados.tex:408` — trocar "+0,094 de F1 macro" por "+0,084" (0,585 − 0,501 = 0,084)
- [ ] `resultados.tex:408` — trocar "+0,061 de AUC OVR" por "+0,056" (0,835 − 0,780 = 0,056)
- [ ] `resultados.tex:408` — a frase "Esse ganho é maior do que o observado na regressão (+0,015)" continua correta ✓
- [ ] Conferir resumo e abstract: "0,50 → 0,59" → com A=0,501 e B=0,585, arredonda para 0,50→0,59 ✓
- [ ] Conferir conclusão (linha 10): "F1 macro da classificação de risco de 0,50 para 0,59" ✓
- [ ] Regenerar `tabelas/tab_v4_classification.tex` com números do report 54, OU deletar o arquivo se não for usado via `\input`

**Arquivos:** `editaveis/resultados.tex`, `tabelas/tab_v4_classification.tex`
**Ref:** P3, report 54

---

### US-004: Corrigir números da metodologia

**Descrição:** Como leitor, quero que os números da metodologia reflitam a v4.

**Acceptance Criteria:**
- [ ] `metodologia.tex:59` — trocar "cobertura climática resultante foi de 90,1% das mesorregião-semanas, variando de 80,0% (2026) a 97,8% (2019)" por "72,1% das mesorregião-semanas; abaixo de 70% nos anos iniciais (1,9% em 2000, quando a rede de estações era pequena), acima de 80% a partir de 2008, com máxima de 97,8% em 2019, como detalhado no Capítulo~\ref{cap:resultados}" (fonte: report 42)
- [ ] `metodologia.tex:57` — conferir que "soma das notificações por mesorregião" agora diz "de 2000 a 2026" e não "de 2018 a 2026". Texto atual: "diferença nula em todos os anos de 2018 a 2026" → corrigir para "de 2000 a 2026"
- [ ] `metodologia.tex:127` — diz "Na série completa, 52,9% das mesorregião-semanas ficaram no nível baixo e 12,1% no nível muito alto". Duas opções:
  - (a) Mudar para proporções do **treino B** (a referência dos percentis): "No treino da série longa, 51,9% das mesorregião-semanas ficaram no nível baixo, 23,9% moderado, 14,4% alto e 9,8% muito alto"
  - (b) Recalcular as proporções na **série completa** da v4 (todos os anos com percentis do treino B) e atualizar
  - **Recomendação:** opção (a), porque os percentis são definidos no treino
- [ ] `metodologia.tex:88` — "188.512 linhas" — conferir que bate com o dataset real (137 meso × ~1376 semanas ≈ 188.512). Conferir com `43_lags_report.json` ou com o total de linhas do gold

**Arquivos:** `editaveis/metodologia.tex`
**Ref:** P7, report 42

---

## Fase 2 — Unificação das Seções v3/v4 e Criação do Apêndice

> Depende da Fase 1 (números corretos antes de mover texto).

### US-005: Criar apêndice com resultados comparativos v3

**Descrição:** Como leitor, quero encontrar a comparação antes/depois das correções em um apêndice.

**Acceptance Criteria:**
- [ ] `tcc.tex:50` — descomentar `\input{editaveis/apendices}`
- [ ] Criar/editar `editaveis/apendices.tex` com um apêndice "Comparação com a Pipeline Anterior às Correções (v3)" contendo, nesta ordem:
  1. Tabela antes/depois (`tab:antes_depois`) movida de `resultados.tex:21–38`, com nota explicando que "A/B/C" aqui se referem a conjuntos de atributos, não a variantes de janela
  2. Seção de classificação v3 (linhas 228–250): tabela `tab:risco` e texto com persistência 0,622, "XGBoost A/B/C" por atributos
  3. Seção SHAP v3 (linhas 191–226): figura `fig_v3_shap_beeswarm`, tabela de limiares `tab:limiares`, texto interpretativo
  4. Seção blindness v3 (linhas 159–189): tabela `tab:blindness`, figura `fig_v3_blindness_comparison`, texto. Manter o marcador `[PENDENTE]` temporariamente (será removido em US-009)
- [ ] No corpo de `resultados.tex`, após remover essas seções, inserir em cada local uma frase de remissão: "A comparação com os resultados da pipeline anterior às correções é apresentada no Apêndice~\ref{ap:comparacao_v3}"
- [ ] Mover as figuras v3 correspondentes para a pasta adequada (podem permanecer em `figuras/resultados/`, referenciadas do apêndice)
- [ ] Atualizar todos os `\label` e `\ref` que apontavam para as seções, tabelas e figuras movidas

**Arquivos:** `tcc.tex`, `editaveis/apendices.tex`, `editaveis/resultados.tex`

---

### US-006: Fundir seções de classificação → só v4 no corpo

**Descrição:** Como leitor, quero uma única seção de classificação de risco nos resultados.

**Acceptance Criteria:**
- [ ] Remover a seção v3 (`resultados.tex:227–250`) — já movida para o apêndice em US-005
- [ ] A seção v4 (linhas 374–408, já corrigida em US-003) passa a ser a **única** seção de classificação no corpo
- [ ] Renomear a seção v4 de "Classificação em Quatro Faixas de Risco (v4)" para "Classificação do Nível de Risco"
- [ ] Atualizar o `\label{sec:res_classificacao_v4}` para `\label{sec:res_risco}` (ou manter ambos com um `\label` duplicado de compatibilidade)
- [ ] Atualizar a lista de seções no parágrafo de abertura (linha 4) — remover referência duplicada
- [ ] Decidir sobre `fig_v4_confusion_matrix.png`: incluí-la na seção de classificação pode ser valioso para mostrar onde o modelo erra (classes intermediárias). Se incluir, adicionar `\begin{figure}` com caption e label

**Arquivos:** `editaveis/resultados.tex`
**Ref:** P4

---

### US-007: Fundir seções de SHAP → só v4 no corpo

**Descrição:** Como leitor, quero uma única seção de SHAP nos resultados, com dados da v4.

**Acceptance Criteria:**
- [ ] Remover a seção v3 (`resultados.tex:191–226`) — já movida para o apêndice em US-005
- [ ] A seção v4 (`resultados.tex:410–422`) passa a ser a seção única, renomeada "Interpretação do Modelo (SHAP)"
- [ ] Atualizar o `\label{sec:res_shap_v4}` para `\label{sec:res_shap}`
- [ ] Adicionar à seção v4 uma tabela de limiares climáticos calculados na v4. Fonte possível: `48_shap_report.json`. Verificar se o report 48 contém os limiares prontos, ou se é necessário gerá-los com um script sobre os modelos salvos
- [ ] Verificar que a variável climática de destaque permanece a temperatura mínima (20.ª posição) com limiar ~13,8°C. Se os limiares mudaram, atualizar a tabela do apêndice v3 com "antes" e a tabela v4 com "depois"
- [ ] A seção deve citar a interpretação biológica dos limiares (atualmente na seção v3, linhas 204–205) — mover esse parágrafo
- [ ] Atualizar referências cruzadas no texto (metodologia, conclusão, síntese, clima)

**Arquivos:** `editaveis/resultados.tex`, `editaveis/apendices.tex`
**Ref:** P5, `48_shap_report.json`

---

## Fase 3 — Re-execução de Análises

### US-008: Re-rodar Optuna com INMET corrigido

**Descrição:** Como autor, quero que os números do Optuna reflitam a rodada com INMET corrigido.

**Acceptance Criteria:**
- [ ] Executar `scripts/49_optuna_tuning_v4.py` no MODELO-PREVISAO com dados corrigidos
- [ ] Atualizar `data/model_ready_v4/49_optuna_report.json`
- [ ] Atualizar `resultados.tex` seção Optuna (linhas 356–359): baseline, best trial, delta
- [ ] Se a conclusão permanece (melhora < 0,005, não adotado): manter texto com números atualizados
- [ ] Se a conclusão mudar (melhora ≥ 0,005): reescrever o parágrafo e discutir implicações
- [ ] Commitar no MODELO-PREVISAO
- [ ] Atualizar `RASTREABILIDADE.md` (remover nota de pendência do Optuna)

**Arquivos:** MODELO-PREVISAO `scripts/49_optuna_tuning_v4.py`, `49_optuna_report.json`; TCC2-DOCS `editaveis/resultados.tex`, `RASTREABILIDADE.md`
**Ref:** P6

---

### US-009: Blindness v4 e remoção dos `[PENDENTE]` de clima

**Descrição:** Como leitor, quero a simulação de atraso na notificação com dados da v4.

**Acceptance Criteria:**
- [ ] Executar `scripts/56_complementos_v4.py` no MODELO-PREVISAO (precisa dos `splits_*/train.parquet` via HuggingFace). Se o Thiago não tiver acesso, o Pedro pode rodar
- [ ] Obter o report de blindness v4 (cenários: completo, atraso 4w, atraso 8w, só clima)
- [ ] Reescrever seção "Clima na Ausência de Dados Epidemiológicos Recentes" (`resultados.tex:159–189` no corpo, ou na posição onde ficou após US-005):
  - Remover `[PENDENTE]` (linha 162)
  - Substituir tabela `tab:blindness` com números v4
  - Substituir `fig_v3_blindness_comparison.png` por nova figura v4
  - Atualizar texto interpretativo
- [ ] Remover `[PENDENTE]` da síntese (`resultados.tex:430`) — completar o item 3 com o resultado da simulação
- [ ] Remover `[PENDENTE]` de `conclusao.tex:10` — completar a frase sobre o papel do clima
- [ ] Nota: a seção v3 de blindness no apêndice (US-005) pode perder o `[PENDENTE]` neste ponto, uma vez que os números v3 ficam como referência "antes" e os v4 como "depois"

**Arquivos:** `editaveis/resultados.tex`, `editaveis/conclusao.tex`, `figuras/resultados/`
**Ref:** T1 (parcial)
**Dependência bloqueante:** P8 (acesso HuggingFace). Se não for aprovado a tempo, o Pedro pode rodar localmente

---

### US-010: Alertas por limiar na v4

**Descrição:** Como autor, quero comparar alertas derivados da regressão com a persistência e o classificador na v4.

**Acceptance Criteria:**
- [ ] Script 56 calcula alertas por limiar (regressão × persistência × classificador). Executar e obter o report
- [ ] Preencher `[PENDENTE]` de `conclusao.tex:12` com a comparação v4
- [ ] Se alertas da regressão superam a persistência (como no snapshot alternativo: F1 0,72 × 0,66): atualizar a conclusão
- [ ] Se **não** superam: manter com números atualizados
- [ ] Atualizar a síntese no final de `resultados.tex` (se aplicável)

**Arquivos:** `editaveis/conclusao.tex`, `editaveis/resultados.tex`
**Ref:** T2, depende de P8

---

### US-011: Aprovar acesso do Thiago ao HuggingFace

**Descrição:** Desbloquear US-009 e US-010 aprovando o acesso ao dataset.

**Acceptance Criteria:**
- [ ] Acessar HuggingFace dataset `pedrolucassantanaf/dengue-tcc2-data`
- [ ] Aprovar o pedido de acesso pendente do Thiago
- [ ] Confirmar que o Thiago consegue baixar os parquets de treino

**Ref:** P8. **Ação manual do Pedro — não automatizável.**

---

## Fase 4 — Limpeza de Repetições, Figuras e Acabamento

### US-012: Limpar figuras e tabelas não referenciadas

**Descrição:** Como autor, quero que o repositório não tenha artefatos mortos.

**Acceptance Criteria:**
- [ ] `fig_v3_regression_delta_mesorregiao.png` — não referenciada. Mover para apêndice (se relevante) ou remover
- [ ] Para cada figura não referenciada em `resultados_v4/`, decidir:
  - `fig_v4_confusion_matrix.png` — **recomendo incluir** na seção de classificação (valioso para mostrar confusão entre classes intermediárias)
  - `fig_v4_gain_comparison.png` — considerar incluir na seção de clima ou remover
  - `fig_v4_r2_by_year.png` — considerar incluir na seção "Desempenho por Ano" ou remover
- [ ] Para cada tabela .tex não usada em `tabelas/`, decidir: usar via `\input` ou remover
- [ ] Verificar que **toda** figura referenciada no texto existe no diretório correto (especialmente após as substituições de US-002)

**Arquivos:** `figuras/resultados/`, `figuras/resultados_v4/`, `tabelas/`
**Ref:** P10

---

### US-013: Reduzir repetições

**Descrição:** Como leitor, quero um texto sem redundâncias.

**Acceptance Criteria:**
- [ ] **Erro de mapeamento INMET:** aparece em resumo, abstract, introdução, objetivos, contribuições, metodologia (tabela+parágrafo), resultados (tabela antes/depois, agora no apêndice), conclusão. Detalhar **só** na metodologia; nos demais, uma frase curta remetendo à Seção~\ref{sec:correcoes}
- [ ] **Árvores não extrapolam e treino em log:** aparece no referencial (sec:xgboost), resultados (linha 110) e conclusão (linha 8). Manter a explicação no referencial; nos resultados e conclusão, usar referência cruzada
- [ ] **Cegueira de dados "otimista":** aparece na metodologia (linhas 211–212), resultados (linha 189) e conclusão (limitações, linha 23). Manter na metodologia e nas limitações; nos resultados, apenas os números
- [ ] Revisão geral: conferir se alguma informação aparece verbatim em mais de dois locais

**Arquivos:** `editaveis/introducao.tex`, `editaveis/referencial_teorico.tex`, `editaveis/metodologia.tex`, `editaveis/resultados.tex`, `editaveis/conclusao.tex`
**Ref:** J1, seção 3 do REVISAO_TCC2.md

---

### US-014: Revisão de português e formatação

**Descrição:** Como leitor, quero um texto sem erros gramaticais e com formatação uniforme.

**Acceptance Criteria:**
- [ ] Revisar todos os .tex editáveis: concordância, regência, pontuação, acentuação
- [ ] Corrigir caixas largas demais:
  - `\texttt` longo na seção SHAP v4 (nomes de variáveis)
  - URL do capítulo de sistema — usar `\url{}` com quebra ou nota de rodapé
- [ ] Verificar que todas as tabelas têm `\fonte{}` e `\label{}`
- [ ] Verificar que todas as figuras têm `\caption{}` antes de `\includegraphics`, `\label{}` e `\fonte{}`
- [ ] Conferir numeração das seções após as remoções/merges
- [ ] Verificar que o sumário, lista de figuras e lista de tabelas estão corretos

**Arquivos:** todos os `editaveis/*.tex`
**Ref:** J2

---

### US-015: Conferir bibliografia

**Descrição:** Como autor, quero que todas as entradas bibliográficas estejam completas.

**Acceptance Criteria:**
- [ ] `yurdakul2020statistical`: verificar autores e número da revista — parecem incompletos
- [ ] Verificar que toda `\cite{}` no texto resolve para uma entrada no .bib
- [ ] Verificar que não há entradas órfãs (no .bib sem citação no texto)
- [ ] Conferir formato numérico `[1]` (opção `[num]` do abntex2)
- [ ] Verificar URLs: SINAN, INMET, HuggingFace, Kaggle, Streamlit — todos devem estar acessíveis

**Arquivos:** `bibliografia.bib`, todos os `editaveis/*.tex`
**Ref:** P11

---

### US-016: Verificar notebooks do Kaggle

**Descrição:** Como autor, quero que os notebooks públicos reflitam o pipeline atual.

**Acceptance Criteria:**
- [ ] `v4_02_treino.ipynb`: confirmar hiperparâmetros (n_estimators=1000, max_depth=8, learning_rate=0.05, reg_alpha=0.1, reg_lambda=1.0, min_child_weight=5)
- [ ] `v4_02_treino.ipynb`: confirmar baseline sazonal = "mesma semana do ano anterior" (shift 48, não shift 52)
- [ ] `v4_03_resultados.ipynb`: confirmar que o resumo **não** diz que o XGBoost vence em todas as escalas (na escala original, a persistência vence em 2024)
- [ ] Se algum número diverge: atualizar e republicar no Kaggle

**Arquivos:** MODELO-PREVISAO `kaggle/v4_02_treino.ipynb`, `kaggle/v4_03_resultados.ipynb`
**Ref:** P12

---

## Fase 5 — Montagem Final e Compilação

### US-017: Preencher dados da banca

**Descrição:** Como autor, quero que a folha de aprovação tenha data e membros corretos.

**Acceptance Criteria:**
- [ ] `informacoes.tex:18` — trocar `\textbf{[A DEFINIR]}` pela data de defesa
- [ ] `informacoes.tex:19–20` — trocar `\textbf{[A DEFINIR — Membro 1/2]}` pelos nomes dos membros da banca
- [ ] Verificar que `fixos/folhaDeAprovacao.tex` usa esses campos

**Arquivos:** `editaveis/informacoes.tex`
**Ref:** T3. **Depende de informação do orientador — pode ficar por último.**

---

### US-018: Rodar gerar_figuras.py e script 53

**Descrição:** Como autor, quero que as figuras e tabelas geradas por script estejam atualizadas.

**Acceptance Criteria:**
- [ ] Executar `monografia/scripts/gerar_figuras.py` (gera `fig_baselines_vs_xgboost.png` e `fig_serie_nacional_teste.png` a partir do report 57)
- [ ] Executar `scripts/53_generate_tcc_outputs.py` no MODELO-PREVISAO (regenera tabelas .tex e figuras v4)
- [ ] Copiar tabelas e figuras atualizadas para `monografia/`
- [ ] Verificar `tab_v4_classification.tex`: B_inmet_enriq deve ter F1_macro=0.5846 (não 0.5778 ou 0.578)
- [ ] Commitar figuras e tabelas atualizadas

**Arquivos:** `scripts/gerar_figuras.py`, `figuras/resultados/`, `tabelas/`
**Ref:** T4 (parcial)

---

### US-019: Atualizar RASTREABILIDADE.md

**Descrição:** Como membro da equipe, quero que a rastreabilidade aponte para o commit de merge final.

**Acceptance Criteria:**
- [ ] Atualizar o commit de referência para o commit de merge final
- [ ] Remover ou marcar como resolvidos os itens da seção "Pendências"
- [ ] Adicionar entrada para o apêndice (figuras/tabelas v3 movidas)
- [ ] Verificar que `RASTREABILIDADE.md:114` ("precisa ser commitado") está resolvido (commit `15e2eb3` ✓)

**Arquivos:** `RASTREABILIDADE.md`
**Ref:** T4

---

### US-020: Compilar e revisar PDF final

**Descrição:** Como autor, quero um PDF compilável sem erros e visualmente correto.

**Acceptance Criteria:**
- [ ] Executar `latexmk -pdf tcc.tex` sem erros
- [ ] Zero warnings de referência indefinida (`??`) ou citação não resolvida
- [ ] `grep -c PENDENTE` no PDF ou .log → **0**
- [ ] `grep -c 'A DEFINIR'` no PDF → **0** (exceto banca se ainda não definida)
- [ ] Sumário: capítulos e seções na ordem correta, incluindo apêndice
- [ ] Lista de figuras e lista de tabelas: todas as entradas existem, nomes fazem sentido
- [ ] Figuras não cortadas nem fora de página
- [ ] Tabelas não ultrapassam margens (especialmente `tab:hiperparametros` que é larga)
- [ ] Numeração de páginas: capa e folha de rosto sem número, pré-textuais em romano, textuais em arábico
- [ ] Apêndice aparece no pós-textual, após a bibliografia

**Arquivos:** `tcc.tex`, todos os `editaveis/*.tex`, `fixos/*.tex`
**Ref:** T4

---

## Requisitos Funcionais

- **FR-1:** Todo número no texto deve ter correspondência exata com um arquivo JSON versionado no MODELO-PREVISAO, documentada em `RASTREABILIDADE.md`
- **FR-2:** Nenhum `[PENDENTE]` no PDF entregue
- **FR-3:** As seções de resultados usam exclusivamente dados da v4 no corpo; v3 fica no apêndice
- **FR-4:** Tabelas geradas (`tabelas/*.tex`) devem corresponder aos reports JSON atuais
- **FR-5:** O PDF compila sem erros com `latexmk -pdf` usando abntex2 `[12pt,oneside,a4paper,num]`
- **FR-6:** Citações no formato numérico `[1]` (opção `[num]`)
- **FR-7:** Toda figura referenciada existe; toda figura existente sem referência é removida ou incluída

## Fora de Escopo

- Retreinar os 9 modelos da v4 (já feito em `a608385`)
- Atualizar o snapshot do SINAN (decisão da equipe: usar o de `a608385`)
- Implementar trabalhos futuros (SARIMA, LSTM, intervalos de previsão)
- Produzir versão .docx ou slides
- Dedicatória, agradecimentos, epígrafe (a critério dos autores)
- Ficha catalográfica oficial (depende da biblioteca da UnB)

## Considerações Técnicas

- **Compilação LaTeX:** template abntex2 com `\usepackage{fixos/customizacoes}`. Compilar com `latexmk` conforme `.latexmkrc`
- **Dependência bloqueante:** US-009 e US-010 dependem de P8 (acesso HuggingFace). Se não concedido a tempo, Pedro roda localmente
- **Tabelas inline vs `\input`:** recomendação é adotar `\input{tabelas/tab_v4_classification.tex}` para a tabela de classificação (evita divergência entre texto e arquivo) e manter as demais inline
- **Scripts a rodar:** `gerar_figuras.py` (2 figuras de baselines), script 53 (11 figuras v4 + 6 tabelas .tex), script 49 (Optuna), script 56 (blindness + alertas). Ordem: 49 → 53 → 56 → gerar_figuras.py
- **A/B/C no apêndice v3:** "A/B/C" significava **conjuntos de atributos** na v3, mas **variantes de janela** na v4. O apêndice deve explicar essa diferença explicitamente

## Métricas de Sucesso

- Zero `[PENDENTE]` no PDF
- Zero `[A DEFINIR]` no PDF (exceto banca se não definida)
- Zero warnings de referência indefinida na compilação
- Todos os 24 valores errados na tabela de classificação corrigidos contra o report 54
- Nenhuma seção com dados da v3 no corpo dos resultados (tudo em apêndice)
- Apêndice com comparação v3 compilando e com labels corretos
- PDF revisado por ambos os autores sem comentários pendentes

## Questões Abertas

1. **Limiares SHAP v4:** o `48_shap_report.json` contém os limiares prontos ou é necessário recalculá-los?
2. **Script 53 regenerável?** Confirmar que roda sem erro com os reports JSON atuais
3. **Confusion matrix:** incluir `fig_v4_confusion_matrix.png` na seção de classificação?
4. **Proporções de classe em "série completa" (metodologia:127):** reportar do treino B (recomendado) ou recalcular para toda a série aplicando os percentis do treino?
5. **Compilação Overleaf:** os autores usam Overleaf? Se sim, confirmar que template compila lá
