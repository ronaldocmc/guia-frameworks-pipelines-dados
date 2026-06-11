# 12. Agentes inteligentes

Agentes inteligentes devem ser tratados como componentes arquiteturais especializados. Eles não devem aparecer apenas como uma caixa genérica chamada “IA”.

## 12.1 Definição operacional

Um agente inteligente é um componente computacional capaz de executar uma tarefa com algum grau de autonomia, utilizando regras, modelos, LLMs, aprendizado de máquina, raciocínio simbólico ou ferramentas externas.

## 12.2 Tipos de agentes

| Tipo | Função |
|---|---|
| Coletor | Busca dados em fontes específicas |
| Validador | Verifica qualidade e conformidade |
| Transformador | Aplica regras de transformação |
| Classificador | Classifica textos, eventos ou registros |
| Explicativo | Gera justificativas e interpretações |
| Recomendador | Sugere ações ou intervenções |
| Monitorador | Detecta drift, anomalias ou falhas |
| Orquestrador | Coordena módulos do pipeline |
| Conversacional | Interage com usuários |
| Auditor | Verifica logs e conformidade |

## 12.3 Níveis de autonomia

| Nível | Descrição | Exemplo |
|---|---|---|
| 0 | Sem autonomia | Script fixo |
| 1 | Analisa e registra | Verifica inconsistências |
| 2 | Recomenda | Sugere intervenção |
| 3 | Executa com validação humana | Gera relatório para aprovação |
| 4 | Executa ações de baixo risco | Atualiza painel automaticamente |
| 5 | Atua autonomamente | Orquestra processos com supervisão posterior |

## 12.4 Template de especificação de agente

1. Nome.
2. Objetivo.
3. Tipo.
4. Módulos relacionados.
5. Entradas.
6. Saídas.
7. Nível de autonomia.
8. Restrições.
9. Políticas de decisão.
10. Logs obrigatórios.
11. Explicabilidade.
12. Validação humana.
13. Critérios de avaliação.

## 12.5 Três exemplos de agentes completos

### Exemplo 1 — Agente de Diagnóstico Semântico

- Entrada: texto do estudante, disciplina, tópico, taxonomia e prompt.
- Saída: classe de dúvida, lacuna conceitual, explicação e recomendação.
- Autonomia: nível 2.
- Restrição: não atribuir nota e exigir validação docente.

### Exemplo 2 — Agente Validador de Qualidade

- Entrada: dataset e schema esperado.
- Saída: relatório de inconsistências.
- Autonomia: nível 1.
- Restrição: não corrigir dados sem regra aprovada.

### Exemplo 3 — Agente Monitorador de Drift

- Entrada: distribuições históricas, métricas atuais e limites.
- Saída: alerta de drift e relatório comparativo.
- Autonomia: nível 2 ou 3.
- Restrição: não substituir modelo automaticamente sem aprovação.

## 12.6 Registro de ação de agente

```json
{
  "id_acao": "acao_001",
  "agente": "Agente_Diagnostico_Semantico",
  "nivel_autonomia": 2,
  "entrada": {"id_interacao": "int_38921", "texto": "Não entendi pilha e fila"},
  "saida": {"classe": "duvida_conceitual", "lacuna": "pilha_vs_fila", "confianca": 0.82},
  "modelo": "llm_x",
  "prompt": "prompt_lacunas_v3",
  "validacao_humana": true,
  "status": "pendente_validacao"
}
```

## 12.7 Avaliação de agentes

| Dimensão | Pergunta | Evidência |
|---|---|---|
| Correção | O agente acerta? | Acurácia, F1, concordância humana |
| Consistência | Responde de forma estável? | Testes repetidos |
| Explicabilidade | Justifica suas saídas? | Avaliação qualitativa |
| Rastreabilidade | Registra ações? | Logs completos |
| Governança | Respeita restrições? | Auditoria |
| Utilidade | Ajuda o usuário? | Avaliação com especialistas |
