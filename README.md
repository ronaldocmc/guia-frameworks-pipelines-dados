# Guia Técnico-Metodológico para Frameworks, Arquiteturas e Pipelines de Dados

Este repositório contém um guia completo para alunos de Iniciação Científica, Mestrado e Doutorado que precisam **propor, especificar, implementar e avaliar** frameworks, arquiteturas e pipelines de dados.

O material foi organizado para apoiar propostas com:

- pipelines de dados;
- governança;
- qualidade;
- rastreabilidade;
- proveniência;
- reprodutibilidade;
- explicabilidade;
- agentes inteligentes;
- implementação de referência;
- avaliação científica.

## Como usar

1. Leia os capítulos em `docs/`.
2. Use os arquivos em `templates/` para especificar seu próprio framework.
3. Consulte os exemplos em `examples/`.
4. Adapte o esqueleto de implementação em `src/framework_skeleton/`.
5. Publique como GitHub Pages com MkDocs.

## Publicação com GitHub Pages

```bash
pip install mkdocs mkdocs-material
mkdocs serve
mkdocs build
mkdocs gh-deploy
```

Também há um workflow em `.github/workflows/deploy.yml` para publicação automática.
