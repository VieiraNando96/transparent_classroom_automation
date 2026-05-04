# Automação Transparent Classroom (Playwright + Python)

Projeto modular para cadastrar subgrupos e lições no Transparent Classroom com base na planilha:

- `/home/ubuntu/Uploads/waseca_transparent_classroom_lessons.xlsx`

## Estrutura

- `config.py`: configurações centrais (URL, credenciais, caminhos, seletores)
- `etl.py`: leitura e transformação do Excel em hierarquia `grupo pai -> subgrupo -> lições`
- `navegacao.py`: funções assíncronas Playwright para login e cadastro
- `main.py`: orquestrador principal com logs e tratamento de erros
- `requirements.txt`: dependências

## Fluxo implementado

Fluxo escolhido conforme requisito:

1. Acessa a área **Waseca Cabinet**.
2. Para cada **grupo pai** (prefixo da coluna `Grupo`):
   - abre o grupo pai;
   - cria (ou ignora se já existir) cada subgrupo;
   - entra no subgrupo e cadastra as lições;
   - ao criar cada lição, abre e salva sua descrição.
3. Duplicatas são ignoradas e a execução continua.

## Instalação (local)

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
pip install -r requirements.txt
playwright install chromium
```

## Execução (local)

```bash
python main.py
```

## Logs

Os logs são gerados automaticamente em:

- `./logs/execucao_YYYYMMDD_HHMMSS.log`

Contêm:

- início/fim de execução
- etapas de navegação
- itens criados
- itens duplicados ignorados
- erros detalhados por grupo/subgrupo/lição

## Observações

- O script usa os seletores CSS informados no arquivo de requisitos.
- O ETL remove duplicatas por combinação `(Grupo, Nome licao)`.
- A hierarquia é inferida pelo prefixo antes do primeiro espaço da coluna `Grupo`.
