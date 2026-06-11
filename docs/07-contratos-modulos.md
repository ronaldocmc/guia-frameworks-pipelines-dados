# 7. Contratos entre módulos

Contratos tornam o framework implementável. Eles definem o que cada módulo exige, produz e garante.

## 7.1 Tipos de contratos

1. **Contrato de entrada**: o que o módulo precisa receber.
2. **Contrato de saída**: o que o módulo deve produzir.
3. **Contrato de qualidade**: critérios mínimos para aceitar a saída.
4. **Contrato de erro**: falhas previstas e tratamento.
5. **Contrato de governança**: permissões, restrições e validações.

## 7.2 Exemplo geral de contrato

```json
{
  "modulo": "M3_Transformacao",
  "versao": "1.0",
  "entrada": {
    "dataset": {"formatos": ["csv", "parquet"], "obrigatorio": true},
    "schema": {"formato": "json", "obrigatorio": true},
    "regras": {"formato": "yaml", "obrigatorio": true}
  },
  "saida": {
    "dataset_transformado": "parquet",
    "relatorio_qualidade": "html",
    "log_execucao": "json",
    "linhagem": "json"
  },
  "qualidade_minima": {
    "completude": 0.95,
    "duplicidade_maxima": 0.02,
    "rastreabilidade": 1.0
  }
}
```

## 7.3 Três exemplos de contrato por domínio

### Exemplo 1 — Educação

```json
{
  "modulo": "M2_Extracao_AVA",
  "entrada": {"fonte": "Moodle", "periodo": "2025", "permissao": true},
  "saida": {"interacoes": "parquet", "metadados": "json"},
  "restricoes": ["anonimizar_id_estudante", "registrar_disciplina"]
}
```

### Exemplo 2 — LLM

```json
{
  "modulo": "M4_Classificacao_LLM",
  "entrada": {"texto_anonimizado": "string", "prompt": "prompt_lacunas_v3"},
  "saida": {"classe": "string", "explicacao": "string", "confianca": "float"},
  "restricoes": ["salvar_prompt", "salvar_resposta", "exigir_validacao_humana"]
}
```

### Exemplo 3 — Geoespacial

```json
{
  "modulo": "M2_Validacao_Geometria",
  "entrada": {"camada": "shapefile", "crs_esperado": "EPSG:4326"},
  "saida": {"camada_validada": "geojson", "relatorio_geometria": "html"},
  "qualidade_minima": {"geometrias_validas": 0.99}
}
```

## 7.4 O que o aluno deve evitar

- Entradas vagas como “dados”.
- Saídas vagas como “resultado”.
- Ausência de erros previstos.
- Falta de critérios mínimos de qualidade.
- Contratos sem ligação com implementação.
