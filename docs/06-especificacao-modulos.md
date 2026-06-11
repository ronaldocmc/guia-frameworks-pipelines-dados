# 6. Especificação formal de módulos

Cada módulo deve ser descrito de modo uniforme. O objetivo é permitir que a especificação seja transformada em implementação.

## 6.1 Template obrigatório

Todo módulo deve conter:

1. nome;
2. objetivo;
3. responsabilidade;
4. fora do escopo;
5. entradas;
6. processamento;
7. saídas;
8. artefatos;
9. metadados;
10. contratos;
11. critérios de qualidade;
12. erros previstos;
13. dependências;
14. critérios de avaliação;
15. exemplo de implementação.

## 6.2 Exemplo 1 — Módulo de ingestão

### Objetivo

Receber dados brutos de fontes autorizadas, validar estrutura mínima, registrar metadados iniciais e armazenar versão original.

### Entradas

| Entrada | Tipo | Obrigatória | Exemplo |
|---|---|---|---|
| fonte | API/CSV/SQL | Sim | Moodle |
| schema | JSON/YAML | Sim | schema_interacoes.json |
| política | YAML | Não | politica_dados.yaml |

### Saídas

| Saída | Tipo | Exemplo |
|---|---|---|
| dataset_raw | Parquet/CSV | interacoes_raw_v1.parquet |
| log_ingestao | JSON | log_exec_001.json |
| metadados | JSON | metadata_dataset.json |

### Critérios

- 100% dos campos obrigatórios presentes;
- origem registrada;
- versão inicial criada;
- log de execução salvo.

## 6.3 Exemplo 2 — Módulo de classificação semântica com LLM

### Objetivo

Classificar interações textuais segundo uma taxonomia de categorias ou lacunas conceituais.

### Entradas

1. texto anonimizado;
2. contexto da disciplina;
3. taxonomia;
4. prompt versionado;
5. parâmetros do modelo.

### Saídas

1. classe semântica;
2. lacuna conceitual;
3. justificativa;
4. confiança;
5. log do prompt e resposta;
6. status de validação.

### Critérios

- aderência à taxonomia;
- consistência entre execuções;
- presença de justificativa;
- rastreabilidade do prompt;
- validação docente quando necessário.

## 6.4 Exemplo 3 — Módulo de explicabilidade

### Objetivo

Gerar explicações associadas aos resultados de modelos ou agentes, preservando vínculo com dados, modelo, método explicativo e decisão.

### Entradas

1. modelo treinado;
2. dataset de explicação;
3. método explicativo;
4. parâmetros;
5. identificador da decisão.

### Saídas

1. explicações locais;
2. explicações globais;
3. ranking de variáveis;
4. relatório interpretativo;
5. metadados da explicação.

## 6.5 Exemplo 4 — Módulo de monitoramento

### Objetivo

Monitorar qualidade, drift, falhas, mudanças de distribuição e degradação de desempenho.

### Exemplos de métricas

1. PSI para drift de variáveis;
2. queda de F1 ou AUC;
3. aumento de valores ausentes.

## 6.6 Exemplo 5 — Módulo de catálogo

### Objetivo

Organizar datasets, modelos, features, prompts, relatórios e agentes disponíveis no framework.

### Exemplos de consultas

1. Quais datasets existem para determinada disciplina?
2. Qual modelo foi treinado com determinado dataset?
3. Quais prompts estão aprovados para uso no agente semântico?
