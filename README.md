# Telecom Intelligence & AI

**Brasil · 2023–2025 · Microsoft Fabric**  
Projeto independente de André Lutes Galvão · [English](docs/EN.md) · [Como executar](docs/EXECUCAO.md) · [Medidas DAX](powerbi/measures.dax)

## Qual serviço concentra mais reclamações?

Em 2025, a telefonia móvel registrou **683.586 reclamações**, acima das **470.810** da banda larga fixa. Quando se leva em conta o tamanho da base, a comparação se inverte. A taxa da banda larga fixa foi **3,39 vezes** a da telefonia móvel.

![Indicadores nacionais em 2025 e comparação com 2023 e 2024](dashboard/Telecom_Intelligence.png)

Esta é a versão web com dados anuais. Para explorar os anos e alternar entre português e inglês, baixe [o painel HTML](dashboard/Telecom_Intelligence.html) e abra-o no navegador. O [relatório Power BI](notebooks/05_Power_BI.ipynb) usa o modelo semântico para filtrar por mês e UF.

| Ano | Reclamações fixas | Reclamações móveis | Taxa fixa | Taxa móvel |
|---|---:|---:|---:|---:|
| 2023 | 373.608 | 683.648 | 0,6585 | 0,2256 |
| 2024 | 437.536 | 619.572 | 0,7168 | 0,1979 |
| 2025 | 470.810 | 683.586 | 0,7234 | 0,2133 |

**Taxa por mil acessos-mês** = 1.000 × soma das reclamações ÷ soma dos acessos mensais. Um acesso ativo durante doze meses contribui com doze acessos-mês. O cálculo pondera o tamanho das bases e evita dar o mesmo peso a municípios de portes diferentes.

De 2024 a 2025, o volume cresceu 7,60% na fixa e 10,33% na móvel. Na móvel, houve recuperação após a queda de 2024. O total de 2025 ficou 62 reclamações abaixo de 2023. Uma próxima investigação seria separar, por UF e assunto, onde o volume e a taxa aumentaram juntos.

## Dos arquivos à análise

| Etapa | Decisão técnica | Saída |
|---|---|---|
| [01 · Engenharia](notebooks/01_data_engineering.ipynb) | Integrar quatro arquivos Parquet de Anatel e IBGE com PySpark e Delta Lake | 200.520 chaves únicas de município e mês |
| [02 · Ciência de dados](notebooks/02_data_science.ipynb) | Comparar UFs e vincular cada mês ao mês seguinte do mesmo município | 194.950 pares mensais consecutivos |
| [03 · Previsão](notebooks/03_machine_learning.ipynb) | Testar regressão linear contra a repetição do último valor observado | Métricas e modelo no MLflow |
| [04 · IA generativa](notebooks/04_generative_ai.ipynb) | Calcular indicadores em SQL e Python e usar o Qwen2.5 em CPU para sugerir investigações | Resumo híbrido em português e inglês |
| [05 · Power BI](notebooks/05_Power_BI.ipynb) | Aplicar uma definição de relatório ao modelo Direct Lake | Quatro cartões, dois filtros e dois gráficos |

A camada Gold cobre 5.570 municípios em 36 meses. A correlação de Pearson entre acessos e reclamações foi 0,9435 na fixa e 0,9506 na móvel. Municípios maiores podem ter mais acessos e mais reclamações. Esses coeficientes sozinhos não determinam a qualidade do serviço.

## Quanto a regressão melhorou a previsão?

Previsão de reclamações móveis por município para o mês seguinte. O corte usa o mês previsto. O treino reúne 161.530 observações até junho de 2025 e o teste reúne 33.420 entre julho e dezembro. A cada previsão, o modelo recebe dados observados do mês anterior.

| Modelo | MAE | RMSE | R² |
|---|---:|---:|---:|
| Último mês observado | 2,0404 | 9,2609 | 0,9939 |
| Regressão linear | 2,0143 | 9,2499 | 0,9939 |

A regressão reduziu o erro absoluto médio em **0,0261 reclamação por município-mês**, cerca de **1,28%**. O ganho foi pequeno, apesar do R² elevado. Antes de adotar o modelo, vale testar outros períodos e comparar erros por porte de município.

O primeiro relatório gerado por IA confundiu volumes e taxas. Na versão pública, o programa calcula os números e o modelo sugere ações qualitativas. As sugestões exigem revisão humana.

[Dados anuais](dashboard/annual.csv) · [Teste local](tests/check.py) · [Reprodução e limites](docs/EXECUCAO.md)
