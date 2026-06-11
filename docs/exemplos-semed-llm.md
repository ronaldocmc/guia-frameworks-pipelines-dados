# Exemplo aplicado: SemED-LLM

## Problema

Interações textuais em AVAs são pouco exploradas para diagnóstico de lacunas conceituais.

## Framework

SemED-LLM é concebido como framework para diagnóstico educacional semântico com modelos de linguagem de grande porte.

## Três módulos exemplares

1. **Pré-processamento textual**: anonimiza, limpa e normaliza interações.
2. **Classificação semântica**: usa LLMs e taxonomia de lacunas.
3. **Validação docente**: permite revisão humana dos diagnósticos.

## Agente inteligente

Agente de Diagnóstico Semântico:

- entrada: texto, contexto, taxonomia e prompt;
- saída: lacuna, explicação e recomendação;
- autonomia: nível 2;
- restrição: não atribuir nota.

## Rastreabilidade

- texto original;
- texto anonimizado;
- prompt;
- resposta do LLM;
- classificação;
- validação docente;
- relatório.
