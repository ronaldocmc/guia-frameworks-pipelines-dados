# Exemplo aplicado: Framework de Fairness

## Problema

Modelos preditivos podem apresentar desempenho desigual entre grupos, gerando decisões injustas ou pouco transparentes.

## Framework

Um framework de fairness deve integrar dados, grupos sensíveis, métricas de viés, estratégias de mitigação, explicabilidade e governança.

## Três módulos exemplares

1. **Caracterização de grupos**: identifica atributos e grupos de análise permitidos.
2. **Medição de fairness**: calcula SPD, DI, EOD, AOD, FPR e FNR por grupo.
3. **Mitigação e auditoria**: aplica estratégias e registra efeitos.

## Artefatos

- relatório de métricas por grupo;
- modelos antes/depois da mitigação;
- logs de decisão;
- evidências de auditoria.

## Avaliação

1. Desempenho global.
2. Desempenho por grupo.
3. Trade-off entre acurácia e fairness.
4. Rastreabilidade das decisões de mitigação.
