# 20. GitHub Pages e organização do guia

Recomenda-se transformar o guia em um repositório GitHub com página publicada via GitHub Pages. Isso facilita atualização, compartilhamento com alunos, versionamento e disponibilização de exemplos.

## 20.1 Estrutura recomendada

```text
guia-frameworks-pipelines-dados/
├── README.md
├── docs/
├── templates/
├── examples/
├── src/
├── tests/
├── mkdocs.yml
└── LICENSE
```

## 20.2 Vantagens do GitHub Pages

- O guia fica acessível como página web.
- Cada atualização fica versionada.
- Os alunos podem baixar templates.
- É possível criar exemplos por projeto.
- Pode-se usar issues para dúvidas frequentes.
- O material pode evoluir como guia permanente.

## 20.3 Como publicar

```bash
pip install mkdocs mkdocs-material
mkdocs serve
mkdocs gh-deploy
```

## 20.4 Como importar para o GitHub

1. Crie um repositório no GitHub.
2. Envie todos os arquivos deste ZIP.
3. Ative GitHub Pages nas configurações.
4. Escolha a branch `gh-pages` se usar `mkdocs gh-deploy`.
5. Atualize o `repo_url` no `mkdocs.yml`.
