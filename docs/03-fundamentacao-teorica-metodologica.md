# 3. Fundamentação teórica e metodológica

A proposta de um framework precisa ser fundamentada teoricamente. Não basta dizer que uma arquitetura é útil; é necessário explicar com quais bases metodológicas, arquiteturais, operacionais e avaliativas ela será concebida.

## 3.1 Design Science Research — DSR

A DSR é indicada para pesquisas que constroem e avaliam artefatos destinados a resolver problemas relevantes. O artefato pode ser um framework, arquitetura, método, modelo, protótipo ou ferramenta.

### Como usar DSR no projeto

1. Identificar o problema.
2. Definir objetivos da solução.
3. Projetar e desenvolver o artefato.
4. Demonstrar o uso.
5. Avaliar o artefato.
6. Comunicar resultados.

### Três exemplos

1. **EdmLens-T**: artefato = framework de engenharia de dados educacionais; avaliação = estudo de caso com pipeline educacional.
2. **SemED-LLM**: artefato = framework para diagnóstico semântico com LLMs; avaliação = comparação com classificação manual e validação docente.
3. **GeoReXAI**: artefato = arquitetura para explicabilidade geoespacial; avaliação = análise de mapas, métricas preditivas e utilidade das explicações.

## 3.2 Action Design Research — ADR

ADR é adequada quando o artefato é construído em interação com um ambiente real, com participação de usuários, especialistas ou instituições.

### Quando usar

- quando professores, gestores ou especialistas participam da construção;
- quando o framework é refinado por ciclos de uso;
- quando a intervenção no ambiente é parte da pesquisa.

### Três exemplos

1. Professores validam categorias de lacunas conceituais em um framework com LLMs.
2. Gestores educacionais avaliam dashboards produzidos por um pipeline.
3. Especialistas em agronomia validam mapas explicativos de um framework geoespacial.

## 3.3 Estudo de caso

O estudo de caso permite demonstrar e avaliar um framework em um contexto real ou realista.

### Elementos mínimos

- contexto;
- unidade de análise;
- fontes de dados;
- procedimentos;
- métricas;
- evidências;
- limitações.

### Três exemplos

1. Aplicar um framework educacional em uma disciplina de Estruturas de Dados.
2. Aplicar um framework de evasão em dados históricos de uma instituição.
3. Aplicar um framework geoespacial em talhões agrícolas com dados foliares.

## 3.4 Pesquisa experimental

A pesquisa experimental é indicada quando o trabalho compara alternativas sob condições controladas.

### Exemplos de comparação

1. Pipeline ad hoc versus framework rastreável.
2. Modelo com e sem explicabilidade integrada.
3. Classificação manual versus agente inteligente com validação humana.

## 3.5 ISO/IEC/IEEE 42010 e descrição arquitetural

A descrição arquitetural deve identificar stakeholders, preocupações, visões, pontos de vista e modelos arquiteturais. Isso ajuda a evitar uma arquitetura genérica e sem justificativa.

### Três exemplos de visões

1. **Visão conceitual**: conceitos e relações do domínio.
2. **Visão de dados**: fluxos, artefatos, schemas e metadados.
3. **Visão operacional**: módulos, execução, testes e implantação.

## 3.6 CRISP-DM e CRISP-ML(Q)

CRISP-DM ajuda a organizar projetos de mineração de dados em fases. CRISP-ML(Q) amplia essa lógica para aprendizado de máquina com qualidade, riscos e manutenção.

### Três usos no framework

1. Organizar o pipeline de dados.
2. Definir tarefas e saídas por fase.
3. Planejar avaliação, implantação e monitoramento.

## 3.7 DataOps e MLOps

DataOps e MLOps fornecem fundamentos práticos para automação, versionamento, integração contínua, testes, monitoramento, reprodutibilidade e manutenção.

### Três exemplos

1. Versionar datasets com DVC.
2. Registrar experimentos com MLflow.
3. Orquestrar pipelines com Airflow, Prefect ou Dagster.

## 3.8 W3C PROV, FAIR e rastreabilidade

W3C PROV oferece base para representar proveniência por entidades, atividades e agentes. FAIR orienta que dados e artefatos sejam encontráveis, acessíveis, interoperáveis e reutilizáveis.

### Três exemplos

1. Registrar que um modelo foi gerado por treinamento usando determinado dataset.
2. Registrar que um relatório foi derivado de métricas e explicações.
3. Registrar que uma recomendação foi produzida por um agente inteligente.

## 3.9 NIST AI RMF e governança de IA

Quando houver IA, LLMs ou agentes inteligentes, o framework deve tratar riscos, governança, monitoramento e responsabilidade.

### Três exemplos

1. Definir que agentes não podem tomar decisões de alto impacto sem validação humana.
2. Registrar prompts, respostas, versões e parâmetros.
3. Avaliar riscos de viés, erro, alucinação e uso indevido.
