# 9. Rastreabilidade, proveniência e linhagem

Rastreabilidade é a capacidade de reconstruir o caminho entre dados de entrada, processos, artefatos intermediários, modelos, explicações, decisões e saídas finais.

## 9.1 O que rastrear

1. Dados originais.
2. Dados transformados.
3. Regras de transformação.
4. Código e versão.
5. Parâmetros.
6. Ambiente computacional.
7. Modelos.
8. Métricas.
9. Prompts.
10. Respostas de LLMs.
11. Ações de agentes.
12. Decisões e validações humanas.

## 9.2 Modelo mínimo de proveniência

| Conceito | Significado | Exemplos |
|---|---|---|
| Entidade | Algo usado ou produzido | dataset, modelo, prompt, relatório |
| Atividade | Processo executado | extração, limpeza, treinamento |
| Agente | Responsável pela atividade | pesquisador, script, LLM, agente |

## 9.3 Três exemplos de linhagem

### Exemplo educacional

```text
dataset_moodle_raw_v1 -> limpeza_v1 -> dataset_limpo_v1 -> features_v1 -> modelo_evasao_v1 -> relatorio_turma_v1
```

### Exemplo com LLM

```text
texto_original -> texto_anonimizado -> prompt_lacunas_v3 -> resposta_llm -> classificacao_validada -> diagnostico_docente
```

### Exemplo geoespacial

```text
shape_talhoes_v1 -> validacao_geometria -> integracao_solo_foliar -> modelo_predicao -> shap_espacial -> mapa_explicativo
```

## 9.4 Registro de proveniência

```json
{
  "entidade_gerada": "relatorio_turma_A_v1",
  "foi_derivada_de": ["features_v3", "modelo_evasao_v4", "explicacoes_shap_v2"],
  "atividade": "geracao_relatorio",
  "agente": "script_relatorio.py",
  "parametros": {"turma": "A", "periodo": "2025"},
  "timestamp": "2026-06-11T10:30:00"
}
```

## 9.5 Consultas que o framework deve responder

1. Qual dado originou este resultado?
2. Quais transformações foram aplicadas?
3. Qual agente ou script executou a transformação?
4. Qual versão do código, prompt ou modelo foi usada?
5. Quais parâmetros foram utilizados?
6. Qual explicação fundamentou a decisão?
7. Quem validou a recomendação?
8. O resultado pode ser reproduzido?
9. Há registros suficientes para auditoria?
10. Que artefatos foram derivados deste dado?

## 9.6 Métricas de rastreabilidade

| Métrica | Descrição |
|---|---|
| Cobertura de linhagem | Percentual de artefatos com origem registrada |
| Cobertura de parâmetros | Percentual de execuções com parâmetros salvos |
| Cobertura de agentes | Percentual de ações de agentes registradas |
| Reconstruibilidade | Capacidade de reconstruir caminho entrada-saída |
| Auditabilidade | Presença de logs, versões, responsáveis e evidências |
