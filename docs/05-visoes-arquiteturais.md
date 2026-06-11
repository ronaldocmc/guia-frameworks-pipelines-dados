# 5. Visões arquiteturais do framework

Uma arquitetura de framework deve ser descrita por múltiplas visões. Cada visão atende a uma preocupação diferente e evita que o framework seja apenas uma figura única.

## 5.1 Visão conceitual

Apresenta os conceitos principais do domínio e suas relações.

### Três exemplos

1. Educação: estudante, disciplina, atividade, interação, desempenho, risco, intervenção.
2. LLMs educacionais: texto, prompt, taxonomia, classificação, explicação, validação.
3. Geoespacial: camada, coordenada, talhão, variável, predição, mapa, explicação.

## 5.2 Visão lógica

Descreve módulos, responsabilidades e dependências.

### Exemplo genérico

```text
Fontes -> Extração -> Transformação -> Integração -> Armazenamento -> Modelagem -> Explicabilidade -> Relatório
                 \                         |                         /
                  \---- Governança, Proveniência, Qualidade ---------/
```

## 5.3 Visão de dados

Mostra os dados e artefatos que atravessam a arquitetura.

### Três exemplos

1. `dataset_raw_v1` → `dataset_limpo_v1` → `features_v1` → `modelo_v1`.
2. `texto_original` → `texto_anonimizado` → `prompt` → `resposta_llm` → `diagnostico`.
3. `shape_talhoes` → `atributos_solo` → `modelo` → `shap_espacial` → `mapa`.

## 5.4 Visão operacional

Define como o pipeline será executado.

### Exemplos

1. Execução local por scripts Python.
2. Execução orquestrada por Prefect ou Airflow.
3. Execução containerizada com Docker.

## 5.5 Visão de governança

Define papéis, políticas, acesso, privacidade, supervisão e auditoria.

## 5.6 Visão de rastreabilidade

Define como dados, processos, modelos, decisões e agentes são registrados.

## 5.7 Decisões arquiteturais

Toda decisão relevante deve ser registrada.

### Exemplo de ADR — Architecture Decision Record

```md
# ADR-001: Uso de arquivos Parquet para dados processados

## Contexto
O pipeline manipula datasets tabulares de médio porte.

## Decisão
Usar Parquet para armazenamento intermediário.

## Justificativa
Parquet é eficiente, preserva schema e integra-se bem ao ecossistema Python.

## Consequências
Exige bibliotecas como pyarrow ou fastparquet.
```
