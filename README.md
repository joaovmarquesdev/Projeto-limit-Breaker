# Limit Breaker

> Supere quem você era ontem.

O Limit Breaker é uma aplicação de organização e desenvolvimento pessoal construída em Python, com foco no gerenciamento financeiro, acompanhamento de treinos e planejamento alimentar.

Este é meu primeiro projeto pessoal de programação. Ele surgiu da vontade de transformar necessidades da minha rotina em soluções desenvolvidas por mim, colocando em prática os conhecimentos adquiridos durante meus estudos.

O projeto funciona diretamente pelo terminal, possui uma interface em português e utiliza arquivos JSON para armazenar os dados localmente.

## Funcionalidades

###  Minha Carteira

- Registro de receitas e despesas.
- Consulta de saldo disponível.
- Histórico de movimentações.
- Edição e exclusão de movimentações.
- Categorização de despesas.
- Ajuste manual de saldo.
- Resumo financeiro mensal.

###  Planejamento Financeiro

- Definição de limites mensais de gastos.
- Criação, atualização e exclusão de metas financeiras.
- Adição e retirada de valores das metas.
- Acompanhamento percentual do progresso.
- Consulta de orçamentos de diferentes meses.
- Identificação de limites ultrapassados.
- Integração com o saldo atual da carteira.
- Reconhecimento de metas independentemente de espaços e letras maiúsculas.

Os valores destinados às metas são controlados manualmente e não alteram automaticamente o saldo da carteira.

### ️ Meus Treinos

- Personalização da rotina semanal.
- Consulta do treino planejado para o dia.
- Registro de treinos concluídos, parciais e dias de descanso.
- Histórico de atividades.
- Edição e exclusão de registros anteriores.
- Registro de observações.
- Resumo semanal de desempenho.

###  Progressão de Carga

- Cadastro de exercícios.
- Registro de cargas em quilogramas.
- Controle de séries e repetições.
- Histórico individual por exercício.
- Comparação entre cargas registradas.
- Exclusão de registros de carga.

###  Planejamento Alimentar

- Cadastro de refeições e horários.
- Importação de tabelas alimentares.
- Visualização prévia antes do salvamento.
- Edição e exclusão de refeições.
- Substituição do plano alimentar.
- Acompanhamento diário das refeições realizadas.

## Tecnologias utilizadas

- Python 3.13.14
- JSON
- Git
- GitHub
- PyCharm

O projeto utiliza exclusivamente a biblioteca padrão do Python, sem necessidade de instalar dependências externas.

## Estrutura do projeto

| Arquivo | Responsabilidade |
| --- | --- |
| `main.py` | Menu principal e navegação entre os módulos |
| `carteira.py` | Gerenciamento das movimentações financeiras |
| `planejamento.py` | Metas financeiras, orçamento e integração dos módulos |
| `treinos.py` | Rotina semanal e registros de atividades |
| `atividades.py` | Controle de cargas e atividades complementares |
| `dieta.py` | Gerenciamento do plano alimentar |
| `valores.py` | Conversão e validação de valores numéricos |
| `armazenamento.py` | Leitura e gravação de arquivos JSON |
| `cores.py` | Padronização visual da interface no terminal |
| `.gitignore` | Exclusão de arquivos locais do versionamento |

## Como executar

### Pré-requisitos

- Python 3.13 instalado.
- Terminal ou ambiente de desenvolvimento Python.

### Execução

Baixe ou clone o repositório, abra o terminal na pasta do projeto e execute:

```bash
python main.py
```

O programa apresentará o menu principal com as seguintes opções:

```text
========================================
             LIMIT BREAKER
========================================

Supere quem você era ontem.

[1] Minha Carteira
[2] Meus Treinos
[0] Sair
```

Também é possível executar os módulos principais separadamente.

```bash
python carteira.py
```

```bash
python treinos.py
```

## Importação de refeições

Para cadastrar um plano alimentar, acesse:

**Meus Treinos → Plano alimentar → Adicionar refeições**

As refeições devem seguir o formato abaixo.

```text
Horário | Refeição | Alimentos e porções
08:00 | Café da manhã | 2 ovos e 1 banana
12:30 | Almoço | 150 g de arroz e 120 g de frango
16:00 | Lanche da tarde | 1 iogurte e 30 g de aveia
19:30 | Jantar | 150 g de batata-doce e 2 ovos
FIM
```

Cada refeição deve ocupar uma linha. Ao finalizar, digite `FIM`, confira a prévia e confirme o salvamento.

O exemplo acima demonstra apenas o formato de importação de dados.

## Armazenamento e privacidade

Os dados são armazenados localmente em arquivos JSON, criados conforme a utilização do programa.

| Arquivo | Dados armazenados |
| --- | --- |
| `dados_carteira.json` | Saldo inicial e movimentações financeiras |
| `dados_treinos.json` | Rotina semanal e histórico de treinos |
| `dados_planejamento.json` | Metas, limites financeiros, cargas e refeições |

Os arquivos de dados pessoais devem permanecer fora do versionamento por meio do `.gitignore`.

A aplicação não possui integração bancária, armazenamento em nuvem ou envio automático de informações para serviços externos.

## Conhecimentos aplicados

Durante o desenvolvimento deste projeto, venho colocando em prática conceitos como:

- Lógica de programação.
- Estruturas condicionais e de repetição.
- Funções e parâmetros.
- Listas, tuplas e dicionários.
- Manipulação e normalização de strings.
- Validação de entradas.
- Tratamento de exceções.
- Manipulação de datas e horários.
- Persistência de dados com JSON.
- Modularização de código.
- Separação de responsabilidades.
- Refatoração e reutilização de funções.
- Testes funcionais.
- Versionamento com Git e GitHub.

## Evolução do projeto

### Dezembro de 2026 — Primeira versão

O desenvolvimento começou com a criação de uma carteira digital de controle manual, permitindo registrar movimentações financeiras e acompanhar o saldo disponível.

Posteriormente, o projeto recebeu seu segundo módulo, destinado à organização e ao acompanhamento de treinos.

### Dezembro de 2026 — Última atualização do ano

Encerro 2026 com a maior refatoração do Limit Breaker desde o início do seu desenvolvimento.

Nesta atualização, implementei novas funcionalidades e reorganizei a estrutura interna do projeto para facilitar sua manutenção e futuras expansões.

Entre as principais mudanças estão:

- Implementação do planejamento financeiro.
- Criação de metas e limites mensais de gastos.
- Implementação da progressão de carga.
- Desenvolvimento do módulo de planejamento alimentar.
- Aprimoramento da edição e exclusão de registros.
- Reorganização e modularização do código.
- Melhoria das validações e do tratamento de entradas.
- Padronização da interface no terminal.
- Aprimoramento da experiência do usuário.

Durante os testes, também identifiquei situações que poderiam dificultar a utilização do programa. Uma delas foi a busca por metas financeiras cadastradas com espaços diferentes dos informados pelo usuário.

A partir disso, implementei a normalização dos nomes, permitindo que entradas como `PS5`, `ps5` e `PS 5` sejam reconhecidas como a mesma meta quando não houver ambiguidade.

Essa atualização representa o encerramento do primeiro ciclo de desenvolvimento do projeto e estabelece a base para as próximas melhorias em 2027.

## Próximos passos — 2027

- [ ] Implementar acompanhamento da evolução do peso corporal.
- [ ] Desenvolver um sistema de acompanhamento de leituras.
- [ ] Implementar gerenciamento de estudos.
- [ ] Criar um sistema de acompanhamento de hábitos.
- [ ] Personalizar o cardápio alimentar por dia da semana.
- [ ] Ampliar a cobertura de testes automatizados.
- [ ] Estudar a utilização de bancos de dados relacionais.
- [ ] Desenvolver uma interface gráfica.

## Sobre o projeto

O Limit Breaker acompanha minha evolução como estudante e desenvolvedor.

Utilizo este projeto como uma oportunidade para solucionar problemas do cotidiano, consolidar meus conhecimentos em Python e desenvolver progressivamente minha autonomia na programação.

Cada atualização representa uma nova oportunidade de identificar problemas, estudar soluções e melhorar a qualidade do meu código.

---

**Desenvolvido por João Victor Marques**

Estudante de Análise e Desenvolvimento de Sistemas.

📅 Início do projeto: Dezembro de 2026

🔗 [Meu perfil no GitHub](https://github.com/joaovmarquesdev)