# Automação Transparent Classroom

Projeto modular em **Python + Playwright** para cadastrar automaticamente **subgrupos** e **lições** no **Transparent Classroom** com base em uma planilha Excel.

Este projeto foi desenvolvido para apoiar um fluxo real de cadastro de conteúdo Montessori, reduzindo trabalho manual repetitivo e aumentando a confiabilidade da operação.

## Visão geral

A automação lê uma planilha com a estrutura pedagógica das lições e executa o cadastro no sistema na seguinte ordem:

1. acessa a área **Waseca Cabinet**;
2. percorre os **grupos pai**;
3. cria ou ignora **subgrupos** já existentes;
4. entra em cada subgrupo;
5. cadastra as **lições**;
6. abre cada lição e grava sua descrição;
7. ignora duplicatas sem interromper a execução.

## Estrutura do projeto

- `main.py`  
  Orquestrador principal da automação. Responsável por iniciar o navegador, autenticar o usuário, percorrer a hierarquia e registrar logs.

- `config.py`  
  Centraliza configurações do projeto, como URL, credenciais carregadas via `.env`, caminhos, seletores e parâmetros de execução.

- `etl.py`  
  Responsável por ler a planilha Excel e transformá-la em uma hierarquia organizada:  
  `grupo pai -> subgrupo -> lições`

- `navegacao.py`  
  Contém as funções assíncronas de navegação com Playwright para login, criação de grupos, criação de lições e cadastro de descrições.

- `requirements.txt`  
  Lista das dependências do projeto.

- `dados/`  
  Pasta esperada para armazenar a planilha de entrada.  
  **Essa pasta não foi commitada no repositório por conter dados operacionais do projeto.**

- `.env`  
  Arquivo de ambiente com variáveis sensíveis, como URL e credenciais.  
  **Esse arquivo também não deve ser commitado.**

- `logs/`  
  Pasta onde os logs de execução são gerados automaticamente.  
  Também recomendada para ficar fora do controle de versão.

## Dados de entrada

A automação espera uma planilha Excel com a estrutura necessária para o cadastro das lições.

Exemplo de caminho esperado:

```text
dados/waseca_transparent_classroom_lessons.xlsx
```

## Colunas esperadas na planilha

- Grupo
- Nome licao
- Descricao licao

*Observação: o projeto normaliza pequenas variações de nomes de coluna, como acentuação e caixa.*

## Fluxo implementado

O fluxo foi implementado para atender ao requisito operacional da seguinte forma:

- cada linha da planilha representa uma lição;
- o campo Grupo identifica o subgrupo;
- o grupo pai é inferido pelo prefixo antes do primeiro espaço no nome do grupo;
- o robô cria os subgrupos e cadastra as lições em seguida;
- se algum item já existir, ele é ignorado e a execução continua.

## Requisitos

- Python 3.10+
- Google Chrome / Chromium compatível com Playwright
- acesso válido ao Transparent Classroom
- arquivo .env configurado localmente
- planilha Excel com os dados em dados/

## Instalação

Crie e ative um ambiente virtual:
```
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
```
Instale as dependências:
```
pip install -r requirements.txt
```

Instale o navegador do Playwright:
```
playwright install chromium
```
## Configuração do ambiente

Crie um arquivo .env na raiz do projeto com as variáveis necessárias:

```
URL=https://sua-url-aqui
USUARIO=seu_usuario
SENHA=sua_senha
```

## Estrutura esperada de pastas

## Execução
```
python main.py
```
## Logs
Os logs são gerados automaticamente na pasta logs/ com o nome:
```
logs/execucao_YYYYMMDD_HHMMSS.log
```
Os arquivos de log registram:

- início e fim da execução;
- etapas de navegação;
- criação de grupos e lições;
- itens duplicados ignorados;
- erros detalhados por grupo, subgrupo ou lição.

## Tecnologias utilizadas

- Python
- Playwright
- Pandas