# PRD: Ajustes do orientador (01/12) — parte do Pedro

## Introdução

O orientador apontou alegações do texto que os números não sustentam e pendências de forma. O PR #8 do Thiago já foi mergeado na `main` (`b0d0f45`) e resolveu a parte dele: título, resumo, introdução, Seção 6.1, referências e as figuras 1, 2, 3 e 5. Este PRD cobre **só o que sobrou para o Pedro**: o Cap. 4 (Resultados e Discussão), a metodologia, a lista de Limitações e as figuras 4 e 17.

Estado verificado na `main` (compilada, sem erro; numeração atual das figuras):

- `resultados.tex` e `metodologia.tex` **não foram tocados** pelo PR #8; todas as pendências do Cap. 4 continuam abertas.
- A Fig. 4 é o esquema do XGBoost (`referencial_teorico.tex`, TikZ, `fig:schematic_xgboost`).
- A Fig. 17 é o gráfico de atraso na notificação v3 (`apendices.tex`, `fig_v3_blindness_comparison.png`, gerado por `MODELO-PREVISAO/scripts/28_train_blindness_v3.py`, função `plot_blindness_comparison`).
- A metodologia já tem uma frase sobre SARIMA/SARIMAX (`metodologia.tex` ~linha 189), mas não justifica XGBoost em vez de RF/LSTM.
- O PDF compila com `latexmk` no Mac.

**P-4 (painel):** respondido. O painel (`MODELO-PREVISAO/dashboard/app.py:19-20, 809-815`) serve o **modelo completo de 266 atributos** (`models/regression_v4` e `classification_v4`; variante B e `inmet_enriquecido` como padrão, mais A e C). Não serve o realista (`xgb_B_realista.json` existe, mas o app não carrega). Falta só enviar isso ao Thiago (US-001). Conclusão tirada da leitura do código, app não executado.

## Objetivos

- Corrigir no Cap. 4 e na metodologia as alegações que os números não sustentam.
- Fechar as pendências de discussão e de figura que ficaram com o Pedro.
- Entregar um branch a partir da `main` atual para o Thiago fazer o abstract e o Cap. 5 sem dúvida de número.
- Manter a monografia compilando, sem número divergente entre capítulos.

## Histórias de usuário

### US-001: Responder a P-4 ao Thiago e abrir o branch
**Descrição:** Como Pedro, quero destravar o Thiago e trabalhar num branch limpo.

**Critérios de aceitação:**
- [ ] Mensagem ao Thiago com a resposta da P-4 (modelo completo de 266 atributos, B + `inmet_enriquecido`; não é o realista; API segue municipal legada)
- [ ] Branch `docs/feedback-pedro` criado a partir de `origin/main` (`b0d0f45` ou mais novo)
- [ ] Os PRDs de `tasks/` (untracked) não entram nos commits
- [ ] `latexmk` compila `monografia/tcc.tex` antes de editar (linha de base)

### US-002: Vazamento "marginal" só na regressão, com uma medida só (P-1)
**Descrição:** Como leitor, quero que "marginal" valha só para a regressão e que a 4.2 traga uma única medida.

**Critérios de aceitação:**
- [ ] 4.2 (`resultados.tex`, parágrafo que começa em "Uma auditoria das 96 features", ~linha 26): remover as duas medidas confusas (Δ 0,0005 e a explicação do Δ puro) e manter **só Δ = 0,003** em $R^2_{\log}$, numa frase clara (modelo completo com 266 atributos contra realista sem as 61 consolidadas)
- [ ] "Marginal" fica restrito à regressão, com a frase de contraste: na classificação, o F1 macro cai de 0,585 (266 atributos) para 0,456 (realista)
- [ ] `\nota` da tabela de baselines (~linha 48) alinhada: sem "0,889 contra 0,889" sem ressalva, só o Δ de 0,003
- [ ] Síntese item 4 (~linha 416): "marginal" só na regressão, com o contraste da classificação
- [ ] Síntese item 2 (~linha 414): o "+0,084 de F1 macro" da série longa aparece como **teto** com atributos consolidados
- [ ] Tabela de classificação com F1 0,585 (~linha 307, nota na ~313): título ou nota deixa explícito que é teto (a nota atual já diz, conferir se o título também)
- [ ] Item de Limitações "Vazamento temporal marginal" (`conclusao.tex`) alinhado à mesma frase
- [ ] `grep -n "0[,.]0005"` sem resultado em `editaveis/`
- [ ] Compila sem erro

### US-003: Reescrever "supera todos os previsores" por escala (P-2)
**Descrição:** Como leitor, quero a comparação com os baselines separada por escala, sem superioridade que o teste não mostra.

**Critérios de aceitação:**
- [ ] 4.2 (~linha 28): trocar "supera todos os baselines, incluindo os não-ingênuos" por redação por escala:
  - escala log: XGBoost 0,889; Ridge 0,862; persistência 0,818; climatologia 0,431. O DM foi **só contra a persistência**; contra o Ridge a diferença é de 0,027, **sem teste** (ou com o resultado da US-004)
  - escala original: o Ridge é o melhor (R² 0,788; MAE 200); XGBoost R² 0,395 e MAE 250
- [ ] "O teste de Diebold-Mariano confirma…" vira "consistente com os dados avaliados" e diz contra qual baseline foi feito
- [ ] Síntese item 1 (~linha 413): mesma reescrita; manter MASE 129/137; a frase do momento do pico (48% a até 2 semanas) fica como está, pois a T-2 é do Thiago
- [ ] Todo número conferido em `monografia/dados/fatos_derivados.json` e nas `tabelas/tab_v4_*`; nenhum número novo sem fonte
- [ ] Compila sem erro

### US-004: DM semanal XGBoost × Ridge (P-2, opcional)
**Descrição:** Como autor, quero testar a diferença de 0,027 contra o Ridge.

**Critérios de aceitação:**
- [ ] Novo `MODELO-PREVISAO/scripts/64_dm_xgb_ridge.py`, no formato do `62_dm_clima.py` (reaproveitar `dm_weekly_aggregate` e, se couber, `block_bootstrap`; h=4, perda em log), com o Ridge do `59_baselines_avancados.py`
- [ ] Mesmo conjunto de teste (2024–2026), variante B realista, seed fixo
- [ ] Gera `64_dm_xgb_ridge_report.json` (estatística DM, p-valor, IC se feito)
- [ ] O texto reporta o resultado **qualquer que seja**: com `p ≥ 0,05` a diferença não é distinguível; com `p < 0,05`, "consistente com os dados avaliados", sem "confirma"
- [ ] Se os dados do v4 não estiverem na máquina ou faltar tempo: **pular** e deixar a limitação "teste contra o Ridge não realizado" (a US-003 já cobre esse texto)
- [ ] Commit separado do texto

### US-005: Justificar XGBoost, RF/LSTM e SARIMA/SARIMAX (P-3)
**Descrição:** Como banca, quero saber por que só o XGBoost foi usado.

**Critérios de aceitação:**
- [ ] Parágrafo novo na Seção "XGBoost" de `metodologia.tex` (~linha 134), com as razões documentadas do projeto (confirmar antes com o Thiago/TCC 1; ver Questões em aberto): dados tabulares com muitos ausentes (XGBoost trata NaN nativamente), custo de 9 combinações + walk-forward de 36 modelos, SHAP para árvores, escopo do TCC
- [ ] Diz que RF e LSTM aparecem como melhores em outros estudos citados (Mussumeci e Coelho; Roster et al.), que **não foram comparados aqui** e que as métricas não são comparáveis (outra unidade espacial e horizonte)
- [ ] Reaproveita a frase do SARIMA/SARIMAX (~linha 189), explicando o motivo (um modelo por mesorregião, 137 ajustes, sem a mesma estrutura de atributos) e que fica como trabalho futuro
- [ ] Uma linha em Limitações (`conclusao.tex`): só o XGBoost foi treinado; RF, LSTM e SARIMA/SARIMAX não foram comparados
- [ ] Nenhuma frase dizendo que o XGBoost é melhor que RF ou LSTM
- [ ] Compila sem erro

### US-006: Trocar "confirmado" e "estatisticamente significativo" no Cap. 4 (T-1, opcional)
**Descrição:** Como autor, e só se eu já estiver mexendo nas 4.5 e 4.10 (o Thiago ofereceu essa troca para mim; senão ele faz depois do meu merge), quero tirar do Cap. 4 as afirmações de confirmação que o teste reutilizado não sustenta.

**Critérios de aceitação:**
- [ ] Revisar uma a uma as ocorrências de `confirm|significativ` em `resultados.tex` (estado atual, linhas ~4, 19, 26, 28, 30, 59, 145, 182, 226, 232, 263, 275, 329, 365, 397, 413, 414, 416, 417), principalmente nas 4.5 e 4.10 citadas pelo Thiago
- [ ] Onde o texto afirma efeito por causa de teste, trocar por "consistente com os dados avaliados"
- [ ] **Não** trocar "confirmado" quando for o termo do SINAN (casos confirmados, `qt_confirmados_provaveis`)
- [ ] Manter os valores numéricos e p-valores; mudar só o verbo
- [ ] Frase na 4.1 (ou onde couber) dizendo que o mesmo teste (2024–2026) serve a todas as análises e que não há holdout final
- [ ] Lista das ocorrências trocadas na descrição do PR, para o Thiago só conferir
- [ ] Compila sem erro

### US-007: Discussão explícita na Seção 4.16 (P-5)
**Descrição:** Como banca, quero uma interpretação para cada análise que hoje só tem resultado.

**Critérios de aceitação:**
- [ ] Na 4.16 (`resultados.tex`, ~linha 382), ao menos uma frase de interpretação, com `\ref{}` para a seção do resultado, para cada: walk-forward (instabilidade entre janelas, desvio alto); PSI (drift grande sem queda de desempenho, ligado ao `concept drift` do referencial); Optuna (sem configuração melhor, hiperparâmetros fixos adequados); Distrito Federal (recorte pequeno, o que mostra e o que não generaliza); experimento complementar (outro recorte e outra divisão temporal, consistente com os achados, sem validação independente)
- [ ] Linguagem "consistente com os dados avaliados"; nada de "confirma"
- [ ] A frase da subquestão (iii) (~linha 397, "estatisticamente significativo") também ajustada (junto com a US-006)
- [ ] Compila sem erro

### US-008: Explicar os símbolos da Figura 4 (P-6)
**Descrição:** Como leitor, quero entender cada símbolo do esquema do XGBoost.

**Critérios de aceitação:**
- [ ] Figura é TikZ em `referencial_teorico.tex` (~linhas 44–69, `fig:schematic_xgboost`); não há PNG a editar
- [ ] Texto antes da figura (ou legenda ampliada) explicando: $(\mathbf{x}_i, y_i)$ = atributos e alvo de cada observação de treino; $f_k(\mathbf{x})$ = árvore de regressão $k$; setas com "gradientes da perda" = cada árvore corrige o erro das anteriores; "$\cdots$" = árvores intermediárias; $K$ = número de árvores; $\hat{y}_i=\sum_k f_k(\mathbf{x}_i)$ = previsão final
- [ ] Conferir contra a Seção "Gradient Boosting com XGBoost" (~linha 129) para a notação bater (taxa de aprendizado, se aparecer lá)
- [ ] `\fonte` (Adaptado de Chen e Guestrin) mantido
- [ ] Figura continua dentro da margem; compila sem erro

### US-009: Aumentar as fontes da Figura 17 (P-6)
**Descrição:** Como leitor, quero ler os rótulos do gráfico de atraso v3.

**Critérios de aceitação:**
- [ ] Gerador: `MODELO-PREVISAO/scripts/28_train_blindness_v3.py`, `plot_blindness_comparison` (hoje `figsize=(12, 6)` com texto de 8–12 pt, reduzido a 0,9 da largura do texto, e título em inglês dentro da imagem)
- [ ] Regerar com fontes ≥ 9 pt no tamanho final (menos `figsize` ou fontes maiores), valores com vírgula decimal e 3 casas, **título removido da imagem** (a legenda do LaTeX já descreve) ou em português
- [ ] Os dados vêm do relatório JSON da v3 em `models/blindness_v3` ou `data/model_ready_v3`; não retreinar modelo para isso. Se o JSON de resultados não existir, plotar dos valores da Tabela `tab:blindness_v3` do apêndice
- [ ] PNG novo salvo em `monografia/figuras/resultados/fig_v3_blindness_comparison.png`; script de geração entra no repositório do texto (por exemplo em `monografia/scripts/`) para ficar reproduzível
- [ ] Confere visualmente no PDF (abrir a página do apêndice)
- [ ] Compila sem erro

### US-010: Verificação final e PR
**Descrição:** Como dupla, queremos fechar o Cap. 4 sem inconsistência.

**Critérios de aceitação:**
- [ ] `latexmk` sem erro e sem `??` de referência
- [ ] `grep` sem sobras de "supera todos", "0,0005" e "marginal" fora do contexto da regressão
- [ ] Toda cifra nova confere com `fatos_derivados.json`, tabelas `tab_v4_*` ou relatórios JSON
- [ ] PR para `main` com o que foi feito e o que fica para o Thiago (T-3 painel e Cap. 5; T-1 no Cap. 4, se a US-006 não foi feita; T-2 "antecipa/surtos" no Cap. 4; T-4 abstract por último; Fig. 3 se o orientador insistir)

## Requisitos funcionais

- FR-1: Branch `docs/feedback-pedro` a partir da `main` já com o PR #8.
- FR-2: Na 4.2, uma só medida de vazamento (Δ = 0,003 em $R^2_{\log}$) e uma frase clara.
- FR-3: "Marginal" só para a regressão; citar F1 macro 0,585 → 0,456 na classificação.
- FR-4: Tabela de classificação (266 atributos), o "+0,084" da série longa e o "0,50→0,59" aparecem como teto com atributos consolidados.
- FR-5: Comparação com baselines por escala; sem "supera todos".
- FR-6: DM só é citado contra a persistência, salvo se a US-004 gerar o teste contra o Ridge.
- FR-7: Metodologia traz a justificativa de XGBoost, RF/LSTM e SARIMA/SARIMAX.
- FR-8 (opcional): Trocar "confirmado/confirma/estatisticamente significativo" por "consistente com os dados avaliados" no Cap. 4, exceto o termo do SINAN.
- FR-9: 4.16 ganha frase para walk-forward, PSI, Optuna, DF e experimento complementar.
- FR-10: Fig. 4: explicar cada símbolo.
- FR-11: Fig. 17: regerar com fontes legíveis.
- FR-12: Nenhum número novo sem fonte rastreável.
- FR-13: Em `conclusao.tex`, mexer só na lista de Limitações (vazamento; modelos não comparados; teste contra o Ridge se não for feito). A 6.1 já é do Thiago e já foi mergeada.
- FR-14: Compilação sem erro a cada commit.

## Fora de escopo

- Resumo, abstract, introdução e Seção 6.1 (Thiago; abstract por último).
- Suavizar "antecipa" e "surtos" no Cap. 4 (Seção 4.4, Discussão, Síntese): é da T-2, do Thiago, e deve ser feito depois do merge deste branch.
- Capítulo 5 e o que o texto diz sobre o painel (Thiago, T-3). Aqui só se entrega a resposta da P-4.
- Figuras 1, 2, 3 e 5 e referências (Thiago, já no PR #8).
- Aval do orientador para o novo título.
- Treinar RF, LSTM, SARIMA/SARIMAX ou retreinar o XGBoost; criar holdout novo.
- Atualizar painel ou API para o modelo realista.

## Considerações técnicas

- Repositório `TCC2-DOCS`, pasta `monografia/`: `editaveis/resultados.tex`, `metodologia.tex`, `conclusao.tex` (Limitações), `referencial_teorico.tex` (Fig. 4), `apendices.tex` (Fig. 17).
- Fonte dos números: `monografia/dados/fatos_derivados.json`, `tabelas/tab_v4_*.tex`, relatórios JSON de `MODELO-PREVISAO` (scripts 57–63).
- DM: `MODELO-PREVISAO/scripts/62_dm_clima.py` e `59_baselines_avancados.py`; dados em `MODELO-PREVISAO/data/model_ready_v4`.
- Build: `latexmk -pdf` em `monografia/` (saída para uma pasta de build; não versionar o PDF novo sem querer).
- Ordem sugerida: US-001, US-002, US-003, US-006 (opcional, mesmos trechos da 4.2), US-005, US-007, US-008, US-009, US-004 (opcional), US-010.
- O branch deve entrar antes da passada final do Thiago no Cap. 4 e do abstract.

## Métricas de sucesso

- Zero ocorrência de "supera todos os previsores" e "0,0005" no Cap. 4; "estatisticamente significativo" também, se a US-006 for feita.
- Os cinco itens da US-007 com frase própria na 4.16.
- PDF compila sem erro; referências cruzadas resolvidas.
- Thiago fecha o Cap. 5 e o abstract sem pedir novos números.

## Questões em aberto

1. **Motivo real do XGBoost (US-005):** confirmar com o Thiago ou o TCC 1 antes de escrever, para a justificativa refletir o que foi decidido de fato.
2. **DM XGBoost × Ridge (US-004):** vale rodar? Depende dos dados do v4 locais. Se o resultado for desfavorável, o texto muda de novo.
3. **Tabela de classificação:** manter como teto no Cap. 4 (proposto) ou retirar. A decisão do resumo é do Thiago.
4. **Fig. 17:** o JSON de resultados da v3 está na máquina? Se não, usar os valores da tabela do apêndice.
5. **Fig. 17 no apêndice:** o orientador quer o gráfico legível ou aceitaria cortá-lo? Por padrão, regerar.
