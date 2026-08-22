# Transparent Classroom Automation

Automação desenvolvida em **Python + Playwright + Pandas** para transformar dados estruturados em Excel em cadastros automatizados de conteúdos no **Transparent Classroom**.

O projeto nasceu de uma necessidade real: cadastrar uma grande quantidade de grupos, lições e descrições manualmente exigia um processo repetitivo, demorado e sujeito a inconsistências.

A solução automatiza esse fluxo de ponta a ponta, desde a leitura e transformação dos dados até a interação com a plataforma.

## 🎯 Problema

O cadastro de conteúdos no Transparent Classroom exigia a criação manual de uma estrutura hierárquica composta por:

```text
Grupo pai
└── Subgrupo
    └── Lição
        └── Descrição
```

Realizar esse processo individualmente para diversas lições gerava trabalho operacional repetitivo e aumentava a possibilidade de erros e duplicidades.

## 💡 Solução

Foi desenvolvida uma automação modular capaz de:

* ler os dados de uma planilha Excel;
* transformar os registros em uma estrutura hierárquica;
* autenticar automaticamente na plataforma;
* navegar entre grupos e subgrupos;
* criar conteúdos que ainda não existem;
* cadastrar lições e suas respectivas descrições;
* identificar e ignorar duplicidades;
* registrar as etapas e possíveis erros em logs.

Com isso, a planilha funciona como **fonte estruturada de dados**, enquanto a aplicação executa automaticamente o processo de cadastro na plataforma.

## 🔄 Fluxo da solução

```text
Excel
  ↓
Pandas
  ↓
Transformação dos dados
  ↓
Estrutura hierárquica
  ↓
Python
  ↓
Playwright
  ↓
Transparent Classroom
  ↓
Logs de execução
```

O fluxo separa o processamento dos dados da automação de navegação, facilitando manutenção e evolução da solução.

## 🏗️ Arquitetura do projeto

```text
transparent_classroom_automation/
│
├── main.py
├── config.py
├── etl.py
├── navegacao.py
├── requirements.txt
├── .gitignore
│
├── dados/        # não versionado
├── logs/         # não versionado
└── .env          # não versionado
```

### `main.py`

Orquestrador da aplicação. Responsável por iniciar a execução, autenticar o usuário, coordenar o processamento dos grupos e registrar os eventos da automação.

### `etl.py`

Responsável pela camada de dados.

Lê a planilha utilizando Pandas e transforma os registros em uma estrutura hierárquica:

```text
grupo pai → subgrupo → lições
```

### `navegacao.py`

Concentra as funções assíncronas de automação com Playwright, incluindo:

* autenticação;
* navegação;
* criação de subgrupos;
* criação de lições;
* cadastro de descrições;
* tratamento de itens existentes.

### `config.py`

Centraliza configurações da aplicação, incluindo URLs, caminhos, seletores e variáveis carregadas através do `.env`.

## 📊 Dados de entrada

A aplicação recebe uma planilha Excel contendo os conteúdos que deverão ser cadastrados.

Exemplo:

```text
dados/waseca_transparent_classroom_lessons.xlsx
```

### Colunas esperadas

```text
Grupo
Nome licao
Descricao licao
```

A etapa de transformação normaliza pequenas variações nos nomes das colunas, incluindo diferenças de caixa e acentuação.

Cada registro representa uma lição, e o grupo pai é inferido a partir da estrutura do campo `Grupo`.

## 🛡️ Confiabilidade da automação

Alguns cuidados foram implementados para permitir execuções mais seguras e repetíveis:

* itens existentes são identificados e ignorados;
* uma duplicidade não interrompe toda a execução;
* erros são registrados com contexto;
* credenciais não ficam armazenadas no código;
* dados operacionais não são versionados;
* logs permitem acompanhar e diagnosticar cada execução.

## 📝 Logs

Cada execução gera automaticamente um arquivo:

```text
logs/execucao_YYYYMMDD_HHMMSS.log
```

Os logs registram informações como:

* início e término da execução;
* etapas de navegação;
* criação de grupos e lições;
* itens já existentes;
* erros por grupo, subgrupo ou lição.

## 🛠️ Tecnologias

* **Python** — implementação e orquestração
* **Pandas** — leitura e transformação dos dados
* **Playwright** — automação da aplicação web
* **Excel** — fonte estruturada de entrada
* **python-dotenv** — gerenciamento de configurações e credenciais

## ▶️ Executando o projeto

### Pré-requisitos

* Python 3.10+
* Google Chrome / Chromium
* acesso válido ao Transparent Classroom

### 1. Clone o projeto

```bash
git clone https://github.com/VieiraNando96/transparent_classroom_automation.git
cd transparent_classroom_automation
```

### 2. Crie o ambiente virtual

```bash
python -m venv .venv
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
playwright install chromium
```

### 4. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz:

```env
URL=https://sua-url-aqui
USUARIO=seu_usuario
SENHA=sua_senha
```

### 5. Adicione a planilha

```text
dados/waseca_transparent_classroom_lessons.xlsx
```

### 6. Execute

```bash
python main.py
```

## 🔐 Segurança

Arquivos contendo informações sensíveis ou operacionais não fazem parte do repositório:

```text
.env
dados/
logs/
```

Credenciais devem ser fornecidas exclusivamente por variáveis de ambiente.

## 🚀 Possíveis evoluções

Algumas evoluções possíveis para o projeto incluem:

* execução via interface gráfica;
* validação prévia dos dados de entrada;
* relatório consolidado ao final de cada execução;
* containerização com Docker;
* testes automatizados;
* parametrização para diferentes estruturas de conteúdo.

---

### Sobre o projeto

Este projeto demonstra a aplicação de **Python, transformação de dados e automação de processos** para resolver um problema operacional real, substituindo tarefas manuais repetitivas por um fluxo estruturado, rastreável e reutilizável.
