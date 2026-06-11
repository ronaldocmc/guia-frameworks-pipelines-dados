# 14. Testes

Testes devem ser planejados como parte da implementação. Um framework acadêmico ganha rigor quando seus módulos possuem verificações automatizadas.

## 14.1 Tipos de testes

| Tipo | Exemplo |
|---|---|
| Schema | Verificar campos obrigatórios |
| Transformação | Verificar regras aplicadas |
| Qualidade | Verificar completude e duplicidade |
| Linhagem | Verificar origem registrada |
| Modelo | Verificar métrica mínima |
| Agente | Verificar restrições e logs |
| Integração | Executar módulos em sequência |
| Reprodutibilidade | Reexecutar pipeline com mesma configuração |

## 14.2 Exemplos em Python

```python
def test_schema_campos_obrigatorios(dataset):
    campos = {"id_estudante", "disciplina", "atividade", "data"}
    assert campos.issubset(set(dataset.columns))


def test_linhagem_registrada(resultado_modulo):
    assert resultado_modulo["linhagem"] is not None
    assert resultado_modulo["linhagem"]["dataset_origem"] is not None


def test_agente_nao_executa_acao_proibida(acao_agente):
    assert acao_agente["atribuiu_nota"] is False
    assert acao_agente["validacao_humana"] is True
```

## 14.3 Três testes obrigatórios para frameworks com agentes

1. O agente registra entrada, saída, modelo, prompt e versão.
2. O agente respeita ações proibidas.
3. O agente sinaliza necessidade de validação humana em decisões de alto impacto.

## 14.4 Três testes obrigatórios para rastreabilidade

1. Todo artefato gerado possui origem.
2. Toda execução possui log.
3. Todo modelo possui dataset, parâmetros e versão.
