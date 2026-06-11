# 10. Governança, qualidade, ética e segurança

Governança define papéis, responsabilidades, políticas e controles. Em frameworks acadêmicos, governança não deve ser vista como burocracia, mas como requisito científico para uso responsável de dados e IA.

## 10.1 Papéis e responsabilidades

| Papel | Responsabilidade |
|---|---|
| Pesquisador responsável | Definir protocolo, validar resultados e responder pela pesquisa |
| Engenheiro de dados | Implementar pipelines e controles de qualidade |
| Cientista de dados | Modelar, avaliar e interpretar resultados |
| Especialista do domínio | Validar coerência dos resultados |
| Administrador | Gerenciar infraestrutura e permissões |
| Agente inteligente | Executar ações sob restrições |
| Comitê de ética | Avaliar riscos, consentimento e privacidade |

## 10.2 Qualidade de dados

### Dimensões

1. Completude.
2. Consistência.
3. Validade.
4. Unicidade.
5. Atualidade.
6. Integridade.
7. Representatividade.

### Três exemplos

1. Verificar se todos os registros têm identificador de estudante anonimizado.
2. Verificar se datas de atividade não são posteriores à data de coleta.
3. Verificar se geometrias não possuem polígonos inválidos.

## 10.3 Ética e privacidade

O framework deve prever:

- anonimização;
- minimização de dados;
- controle de acesso;
- supervisão humana;
- explicabilidade;
- não discriminação;
- registro de decisões.

## 10.4 Política mínima de governança

```yaml
politica_governanca:
  acesso:
    dados_identificados: restrito
    dados_anonimizados: pesquisadores_autorizados
    resultados_agregados: professores_e_gestores
  privacidade:
    anonimizar_identificadores: true
    remover_textos_sensiveis: true
  agentes:
    exigir_log: true
    exigir_validacao_humana_para_alto_impacto: true
    bloquear_acoes_nao_autorizadas: true
  auditoria:
    manter_logs: true
    manter_linhagem: true
    manter_versoes: true
```

## 10.5 Segurança

### Três controles mínimos

1. Separar dados brutos identificados de dados anonimizados.
2. Controlar acesso por papel.
3. Registrar quem acessou, alterou ou executou cada etapa.
