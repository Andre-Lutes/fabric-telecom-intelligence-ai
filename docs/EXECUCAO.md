# Reprodução no Microsoft Fabric

[Visão geral](../README.md) · [English](EN.md)

Para visualizar o painel anual, abra o HTML em um navegador. Para conferir os totais locais, execute `python tests/check.py` na raiz com Python 3.10 ou superior. O teste usa apenas a biblioteca padrão.

## Dados de entrada

Use um Lakehouse de teste com esquemas habilitados e configurado como padrão nos notebooks 01 a 04. A execução original começou com quatro arquivos Parquet já preparados em `Files/raw`. A exportação não contém os arquivos, os scripts de preparação anteriores ou os endereços exatos das extrações. A reprodução integral depende de obter entradas equivalentes.

| Arquivo | Linhas originais | Campos usados na análise |
|---|---:|---|
| acessos_banda_larga_fixa.parquet | 200.520 | cod_ibge, periodo, acessos |
| acessos_telefonia_movel.parquet | 200.520 | cod_ibge, periodo, acessos |
| reclamacoes.parquet | 2.786.871 | cod_ibge, periodo, tipo, servico, solicitacoes |
| municipios.parquet | 5.571 | cod_ibge, municipio, uf |

Use códigos IBGE como texto, período no formato AAAA-MM e quantidades inteiras. Os três primeiros arquivos usam dados da Anatel e o cadastro municipal usa o IBGE. A entrada de solicitações deve estar restrita a reclamações. O agrupamento soma `solicitacoes` para SCM, SMP_Pré e SMP_Pós. O número de linhas difere da soma de solicitações.

## Ordem de execução

1. **01** cria quatro tabelas Bronze em modo `ignore`. Se elas já existirem, novos arquivos não atualizam a Bronze. Silver e Gold usam `overwrite`. Execute em ambiente isolado. Na Silver, confira códigos sem correspondência, duplicatas e períodos. O cadastro contém Boa Esperança do Norte (MT), sem acessos no recorte. A Gold registrou 5.570 municípios. Ausências de reclamações passam a zero, o que pressupõe cobertura da fonte. Uma base de acessos nula ou não positiva produz taxa nula.
2. **02** lê `gold.telecom_monthly`. A janela por município mantém apenas meses consecutivos e grava `gold.telecom_ml_dataset`. Perde-se o último mês como origem de previsão de cada município.
3. **03** usa acessos e reclamações dos dois serviços no mês de origem. Registra o experimento `telecom_complaints_prediction` e recarrega o modelo. O teste supõe dados disponíveis ao fechamento do mês. Uma regressão linear pode gerar valores negativos. A avaliação original não fez truncamento.
4. **04** é opcional. Instale a biblioteca na célula indicada antes da consulta SQL. O ambiente original usou Python 3.13 e llama-cpp-python 0.3.38. A instalação pode reiniciar a sessão. O modelo Qwen2.5-1.5B-Instruct Q4_K_M é baixado do repositório Qwen no Hugging Face e verificado no primeiro download. São necessários acesso à internet, espaço e permissão de escrita em Files/models. Revise as respostas antes de usá-las.
5. **05** é opcional e modifica um relatório existente. Use o workspace de teste `fabric-telecom-intelligence-ai` ou adapte o nome no código. Crie o modelo Direct Lake `sm_telecom_intelligence` com a tabela Gold exposta como `telecom_monthly`. Crie separadamente as quatro [medidas](../powerbi/measures.dax), com os formatos dos comentários. Salve um relatório **vazio, de uma página**, chamado `Telecom Intelligence & AI`, conectado a esse modelo. Feche o editor. Execute 05 uma vez com permissão de edição. Não execute sobre o painel já preenchido.

Confira os quatro cartões para 2025 e todas as UFs usando o README. O CSV e o HTML representam uma captura anual estática dos dados. Alterações no Lakehouse não os atualizam automaticamente.
