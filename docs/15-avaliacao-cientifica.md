# 15. Avaliação científica

Avaliar um framework não é apenas mostrar que o protótipo funcionou. A avaliação deve produzir evidências sobre utilidade, viabilidade, qualidade, rastreabilidade, reprodutibilidade e contribuição.

## 15.1 Dimensões de avaliação

1. Funcional.
2. Técnica.
3. Qualidade de dados.
4. Rastreabilidade.
5. Reprodutibilidade.
6. Explicabilidade.
7. Governança.
8. Agentes inteligentes.
9. Utilidade no domínio.
10. Comparação com abordagem ad hoc.

## 15.2 Avaliação funcional

Perguntas:

1. O pipeline executa de ponta a ponta?
2. Os módulos respeitam contratos?
3. As saídas previstas são geradas?

## 15.3 Avaliação técnica

Métricas:

1. tempo de execução;
2. uso de memória;
3. taxa de falhas;
4. volume processado;
5. escalabilidade.

## 15.4 Avaliação de rastreabilidade

Métricas:

| Métrica | Descrição |
|---|---|
| Cobertura de linhagem | Artefatos com origem registrada |
| Cobertura de logs | Execuções com log completo |
| Cobertura de parâmetros | Execuções com parâmetros salvos |
| Cobertura de agentes | Ações de agentes registradas |

## 15.5 Comparação com abordagem ad hoc

| Critério | Pipeline ad hoc | Framework proposto |
|---|---|---|
| Documentação | Parcial | Padronizada |
| Rastreabilidade | Baixa | Alta |
| Reprodutibilidade | Limitada | Controlada |
| Metadados | Ausentes ou informais | Estruturados |
| Logs | Incompletos | Obrigatórios |
| Governança | Informal | Definida |
| Extensibilidade | Baixa | Modular |

## 15.6 Três desenhos de avaliação

### Desenho 1 — Estudo de caso único

Aplicar o framework em um cenário real e avaliar sua execução, rastreabilidade e utilidade.

### Desenho 2 — Comparação controlada

Comparar pipeline ad hoc e framework proposto.

### Desenho 3 — Avaliação com especialistas

Submeter arquitetura, relatórios e explicações a especialistas do domínio.
