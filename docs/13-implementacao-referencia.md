# 13. Implementação de referência

A implementação de referência demonstra que o framework é viável. Ela não precisa ser um produto final completo, mas deve materializar os principais conceitos da proposta.

## 13.1 Estrutura recomendada

```text
framework/
├── docs/
├── configs/
├── data/
│   ├── raw/
│   ├── staged/
│   ├── processed/
│   └── features/
├── metadata/
│   ├── datasets.json
│   ├── executions.json
│   ├── lineage.json
│   ├── models.json
│   └── agents.json
├── src/
│   ├── m1_fontes/
│   ├── m2_extracao/
│   ├── m3_transformacao/
│   ├── m4_integracao/
│   ├── m5_modelagem/
│   ├── m6_explicabilidade/
│   ├── m7_proveniencia/
│   └── agentes/
├── tests/
├── outputs/
├── Dockerfile
├── requirements.txt
└── README.md
```

## 13.2 Três estratégias de implementação

1. **Protótipo mínimo**: scripts simples para demonstrar o fluxo principal.
2. **Framework modular**: módulos Python independentes com contratos e testes.
3. **Pipeline orquestrado**: execução com Airflow, Prefect, Dagster ou similar.

## 13.3 Manifesto do framework

```yaml
framework:
  nome: FrameworkExemplo
  versao: 1.0
  dominio: educacao
modulos:
  - id: M1
    nome: Fontes
    obrigatorio: true
  - id: M2
    nome: Extracao
    obrigatorio: true
  - id: M3
    nome: Transformacao
    obrigatorio: true
agentes:
  - id: A1
    nome: Agente_Validador
    nivel_autonomia: 1
rastreabilidade:
  registrar_dados: true
  registrar_processos: true
  registrar_agentes: true
governanca:
  anonimizar_dados: true
  exigir_validacao_humana: true
```

## 13.4 Tecnologias possíveis

| Necessidade | Exemplos |
|---|---|
| Linguagem | Python, Java, R |
| Armazenamento | PostgreSQL, SQLite, arquivos Parquet |
| Orquestração | Airflow, Prefect, Dagster |
| Versionamento de dados | DVC, LakeFS |
| Experimentos | MLflow, Weights & Biases |
| Qualidade de dados | Great Expectations, Pandera |
| API | FastAPI, Flask |
| Container | Docker |

## 13.5 Execução mínima

```bash
python -m framework_skeleton.run --config configs/pipeline.yaml
```
