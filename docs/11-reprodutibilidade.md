# 11. Reprodutibilidade

Reprodutibilidade é a capacidade de executar novamente o pipeline, nas mesmas condições ou em condições equivalentes, obtendo resultados compatíveis.

## 11.1 O que versionar

| Elemento | Exemplo |
|---|---|
| Código | Git commit |
| Dados | dataset_v3 |
| Configuração | pipeline.yaml |
| Ambiente | Dockerfile |
| Bibliotecas | requirements.txt |
| Modelos | modelo_v4.pkl |
| Prompts | prompt_lacunas_v3.txt |
| Métricas | metricas_v1.json |
| Relatórios | relatorio_v1.pdf |
| Logs | execucao_001.json |

## 11.2 Configuração reprodutível

```yaml
experimento:
  id: exp_001
  seed: 42
  data: 2026-06-11
ambiente:
  python: "3.11"
  docker_image: "framework:v1"
dados:
  dataset: "interacoes_forum"
  versao: "v2"
pipeline:
  modulos: [ingestao, transformacao, classificacao, explicabilidade, relatorio]
modelo:
  tipo: "llm"
  prompt: "prompt_lacunas_v3"
  temperatura: 0.0
rastreabilidade:
  salvar_logs: true
  salvar_linhagem: true
  salvar_prompts: true
```

## 11.3 Três níveis de reprodutibilidade

### Nível 1 — Documental

O aluno documenta dados, código, parâmetros e ambiente.

### Nível 2 — Executável

O pipeline pode ser reexecutado por scripts, notebooks ou CLI.

### Nível 3 — Auditável

A execução pode ser reconstruída por logs, metadados, versões e linhagem.

## 11.4 Três exemplos práticos

1. Salvar a seed usada em modelos de machine learning.
2. Versionar prompts usados em LLMs.
3. Registrar a imagem Docker usada na execução.
