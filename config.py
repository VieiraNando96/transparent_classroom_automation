"""Configurações da automação Transparent Classroom."""

from pathlib import Path

# --- Credenciais e URL ---
URL_SITE = "https://www.transparentclassroom.com/s/4650/classrooms/34567/progress?locale=pt"
USUARIO = "nathalia.silva@imksp.com.br"
SENHA = "green123"

# --- Arquivos ---
BASE_DIR = Path(__file__).resolve().parent
ARQUIVO_EXCEL = Path("./dados/waseca_transparent_classroom_lessons.xlsx")
PASTA_LOGS = BASE_DIR / "logs"

# --- Execução Playwright ---
HEADLESS = False
DEFAULT_TIMEOUT_MS = 15_000
LOAD_TIMEOUT_MS = 60_000
SLOW_MO_MS = 0

# --- Navegação/Fluxo ---
NOME_GRUPO_RAIZ = "Waseca Cabinet"
# o requisito menciona data-id específico no clique de lições
ID_MENU_LICOES = "12695076"

# --- Seletor(es) exatamente conforme requisitos ---
SELECTOR_LOGIN_EMAIL = "#soul_login"
SELECTOR_LOGIN_SENHA = "#soul_password"
BOTAO_ENTRAR_NOME = "Entrar"

SELECTOR_NAV_LESSONS = "#lessons-nav"
SELECTOR_MENU_DATA_ID = f"[data-id='{ID_MENU_LICOES}']"
SELECTOR_NAME = ".name"
SELECTOR_BTN_TEXT = ".Btn__text"

SELECTOR_INPUT_NOVO_GRUPO = "input.form-control[placeholder='Novo nome do grupo']"
SELECTOR_INPUT_NOVA_LICAO = "input.name.form-control[name='name'][placeholder='Novo nome da lição']"
SELECTOR_TEXTAREA_DESCRICAO = "textarea.description.form-control[name='description']"

TEXTO_ADICIONAR_GRUPO = "Adicionar grupo"
TEXTO_ADICIONAR_LICAO = "Adicionar lição"
TEXTO_SALVAR = "Salvar"
