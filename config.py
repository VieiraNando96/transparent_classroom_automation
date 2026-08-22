"""Configurações da automação Transparent Classroom."""

from pathlib import Path
from dotenv import load_dotenv
import os


load_dotenv()

# --- Credenciais e URL ---
URL_SITE = os.getenv("URL")
USUARIO = os.getenv("USUARIO")
SENHA = os.getenv("SENHA")

# --- Arquivos ---
BASE_DIR = Path(__file__).resolve().parent
ARQUIVO_EXCEL = BASE_DIR / "dados" / "waseca_transparent_classroom_lessons.xlsx"
PASTA_LOGS = BASE_DIR / "logs"

# --- Execução Playwright ---
HEADLESS = False
DEFAULT_TIMEOUT_MS = 15_000
LOAD_TIMEOUT_MS = 60_000
SLOW_MO_MS = 0


# --- Navegação/Fluxo ---
NOME_GRUPO_RAIZ = os.getenv("NOME_GRUPO_RAIZ")
ID_MENU_LICOES = os.getenv("ID_MENU_LICOES")

# --- Seletor(es) exatamente conforme requisitos ---
SELECTOR_LOGIN_EMAIL = os.getenv("SELECTOR_LOGIN_EMAIL")
SELECTOR_LOGIN_SENHA = os.getenv("SELECTOR_LOGIN_SENHA")
BOTAO_ENTRAR_NOME = os.getenv("BOTAO_ENTRAR_NOME")

SELECTOR_NAV_LESSONS = os.getenv("SELECTOR_NAV_LESSONS")
SELECTOR_MENU_DATA_ID = f"[data-id='{ID_MENU_LICOES}']"
SELECTOR_NAME = os.getenv("SELECTOR_NAME")
SELECTOR_BTN_TEXT = os.getenv("SELECTOR_BTN_TEXT")

SELECTOR_INPUT_NOVO_GRUPO = os.getenv("SELECTOR_INPUT_NOVO_GRUPO")
SELECTOR_INPUT_NOVA_LICAO = os.getenv("SELECTOR_INPUT_NOVA_LICAO")
SELECTOR_TEXTAREA_DESCRICAO = os.getenv("SELECTOR_TEXTAREA_DESCRICAO")

TEXTO_ADICIONAR_GRUPO = os.getenv("TEXTO_ADICIONAR_GRUPO")
TEXTO_ADICIONAR_LICAO = os.getenv("TEXTO_ADICIONAR_LICAO")

def validar_configuracoes() -> None:
    """Valida as variáveis de ambiente obrigatórias para execução."""
    variaveis_obrigatorias = {
        "URL": URL_SITE,
        "USUARIO": USUARIO,
        "SENHA": SENHA,
    }

    ausentes = [
        nome
        for nome, valor in variaveis_obrigatorias.items()
        if not valor
    ]

    if ausentes:
        raise RuntimeError(
            f"Variáveis de ambiente obrigatórias não configuradas: "
            f"{', '.join(ausentes)}"
        )
TEXTO_SALVAR = os.getenv("TEXTO_SALVAR")
