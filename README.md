# Limit Breaker

> Supere quem você era ontem.

## Sobre o projeto

O Limit Breaker é um projeto pessoal que surgiu da vontade de
organizar melhor minha rotina e acompanhar minha evolução em
diferentes áreas da vida.

Inicialmente, a ideia era desenvolver uma carteira digital para
administrar meu dinheiro. Conforme fui trabalhando no projeto,
percebi que poderia aproveitar a mesma aplicação para resolver
outras necessidades do meu cotidiano.

Foi assim que surgiu a proposta de reunir minhas finanças,
treinos, estudos, leituras e hábitos em um único aplicativo.

## Motivação

Sou uma pessoa curiosa por natureza e apaixonada por tecnologia.
Sempre gostei de entender como as coisas funcionam e encontrar
maneiras de colocar meus conhecimentos em prática.

Como pessoa com deficiência física (PcD), uma das minhas
principais metas pessoais é conquistar cada vez mais autonomia.
Os treinos adaptados, por exemplo, fazem parte da minha rotina,
e acompanhar minha evolução física é algo muito importante
para mim.

Dessa forma, resolvi unir duas coisas que fazem parte da minha
vida: meu interesse pelo desenvolvimento pessoal e minha paixão
pela programação.

O nome Limit Breaker também não foi escolhido por acaso.
Além de ser uma pequena referência ao meu gosto por animes
e jogos, representa a ideia de superar meus próprios limites,
respeitando meu ritmo e valorizando cada conquista.

## Funcionalidades

### Minha Carteira

- Consulta de saldo
- Registro de receitas e despesas
- Histórico de movimentações
- Categorização de gastos
- Edição e exclusão de movimentações
- Ajuste manual de saldo
- Resumo financeiro mensal
- Distribuição de despesas por categoria

### Meus Treinos

- Cadastro e personalização da rotina semanal
- Identificação automática do treino do dia
- Registro de treinos completos e parciais
- Registro de dias de descanso
- Histórico de treinamentos
- Anotações sobre o desempenho
- Acompanhamento da evolução semanal

## Tecnologias utilizadas

- Python 3.13
- JSON
- ANSI Escape Codes
- Git e GitHub

O projeto utiliza exclusivamente bibliotecas padrão do Python,
sem a necessidade de instalar dependências externas.

## Estrutura do projeto

```text
limit-breaker/
├── main.py
├── carteira.py
├── treinos.py
├── armazenamento.py
├── cores.py
├── .gitignore
└── README.md
```

| Arquivo | Responsabilidade |
|---|---|
| main.py | Menu principal e integração dos módulos |
| carteira.py | Gerenciamento financeiro |
| treinos.py | Organização e acompanhamento dos treinos |
| armazenamento.py | Leitura e gravação dos dados |
| cores.py | Identidade visual e formatação do terminal |

## Como executar

Com o Python instalado, clone o repositório:

```bash
git clone https://github.com/joaovmarquesdev/limit-breaker.git
```

Acesse a pasta do projeto:

```bash
cd limit-breaker
```

Execute o programa:

```bash
python main.py
```

Para uma melhor experiência visual, utilize um terminal
compatível com códigos ANSI e cores RGB.

## Armazenamento de dados

Os dados financeiros e os registros de treinamento são
armazenados localmente em arquivos JSON, criados automaticamente
durante a utilização do programa.

Esses arquivos são ignorados pelo Git para evitar a publicação
de informações pessoais.

Atualmente, o gerenciamento financeiro é realizado manualmente,
sem integração com instituições bancárias.

## Histórico de atualizações

### v0.2.1 - 19/12/2026

- Implementação do módulo de treinamentos
- Integração dos módulos pelo menu principal
- Aprimoramento da carteira digital
- Implementação de categorias financeiras
- Edição e exclusão de movimentações
- Ajuste manual de saldo
- Implementação de resumos financeiros e semanais
- Centralização do armazenamento de dados
- Implementação da identidade visual Crimson
- Refatoração e organização do código

### v0.1.0 - 13/12/2026

- Primeira publicação do projeto
- Desenvolvimento da carteira digital
- Registro de receitas e despesas
- Consulta de saldo
- Histórico de movimentações
- Armazenamento de dados em JSON

## Próximas implementações

- [ ] Planejamento financeiro e metas de economia
- [ ] Cadastro individual de exercícios
- [ ] Controle de séries e repetições
- [ ] Acompanhamento da evolução física
- [ ] Gerenciamento de leituras
- [ ] Controle de estudos
- [ ] Acompanhamento de metas e hábitos
- [ ] Testes automatizados
- [ ] Interface gráfica

## Aprendizado

Além da utilidade no meu dia a dia, o Limit Breaker também
é uma forma de acompanhar minha evolução como desenvolvedor.

Atualmente, estou aprofundando meus conhecimentos em Python
através do curso do professor Gustavo Guanabara, do Curso em Vídeo,
e aproveitando o projeto para aplicar os conhecimentos adquiridos
e explorar conceitos que ainda não estudei formalmente.

Minha intenção é continuar aprimorando o aplicativo conforme
adquiro novos conhecimentos e identifico novas necessidades
na minha rotina.

## Sobre mim

Meu nome é João Victor Marques, sou concluinte de Análise e
Desenvolvimento de Sistemas e tenho interesse nas áreas de
desenvolvimento de software, análise de dados e cibersegurança.

Estou em busca da minha primeira oportunidade profissional
na área de TI e quero construir minha carreira trabalhando
com aquilo que sempre despertou minha curiosidade: a tecnologia.

[Meu perfil no GitHub](https://github.com/joaovmarquesdev)

---

Projeto iniciado em dezembro de 2026.