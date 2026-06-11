# 8. Metadados

Metadados são dados sobre dados, processos, modelos, agentes e artefatos. Eles são essenciais para organização, governança, reprodutibilidade e rastreabilidade.

## 8.1 Tipos de metadados

| Tipo | Descrição | Exemplos |
|---|---|---|
| Descritivos | Identificam o ativo | nome, descrição, domínio |
| Estruturais | Descrevem estrutura | campos, tipos, chaves |
| Administrativos | Descrevem gestão | responsável, permissões |
| Qualidade | Descrevem qualidade | completude, validade |
| Proveniência | Descrevem origem | fonte, derivação, atividade |
| Técnicos | Descrevem execução | ambiente, versão, parâmetros |
| Éticos | Descrevem restrições | consentimento, anonimização |
| Agente | Descrevem atuação | prompt, modelo, autonomia |

## 8.2 Exemplo 1 — Metadados de dataset

```json
{
  "id_dataset": "interacoes_forum_v1",
  "nome": "Interações em fóruns",
  "fonte": "Moodle",
  "periodo": "2025-01-01/2025-12-31",
  "formato": "parquet",
  "registros": 15432,
  "campos": ["id_interacao", "id_estudante_hash", "texto", "data"],
  "responsavel": "pesquisador_01",
  "restricao": "anonimizado",
  "versao": "1.0"
}
```

## 8.3 Exemplo 2 — Metadados de modelo

```json
{
  "id_modelo": "evasao_xgb_v4",
  "tipo": "classificador",
  "algoritmo": "XGBoost",
  "dataset_treinamento": "features_v3",
  "metricas": {"auc": 0.91, "f1": 0.84},
  "hiperparametros": {"max_depth": 5, "learning_rate": 0.05},
  "seed": 42,
  "commit": "abc123"
}
```

## 8.4 Exemplo 3 — Metadados de prompt/agente

```json
{
  "id_prompt": "prompt_lacunas_v3",
  "agente": "agente_diagnostico_semantico",
  "modelo_base": "LLM",
  "temperatura": 0.0,
  "taxonomia": "taxonomia_lacunas_v2",
  "requer_validacao_humana": true,
  "restricoes": ["nao_atribuir_nota", "nao_expor_dados_pessoais"]
}
```

## 8.5 Exemplo 4 — Metadados de execução

```json
{
  "id_execucao": "exec_2026_001",
  "pipeline": "pipeline_lacunas_v1",
  "inicio": "2026-06-11T10:00:00",
  "fim": "2026-06-11T10:18:00",
  "status": "concluido",
  "modulos_executados": ["ingestao", "transformacao", "classificacao", "relatorio"],
  "ambiente": "docker_framework_v1",
  "commit": "a1b2c3"
}
```

## 8.6 Exemplo 5 — Metadados de explicação

```json
{
  "id_explicacao": "exp_local_932",
  "modelo": "evasao_xgb_v4",
  "metodo": "SHAP",
  "instancia": "estudante_hash_932",
  "dataset": "features_v3",
  "top_fatores": ["frequencia", "atrasos", "nota_media"],
  "data": "2026-06-11"
}
```
