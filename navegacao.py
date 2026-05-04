"""Funções de navegação Playwright para Transparent Classroom."""

from __future__ import annotations

import asyncio
import logging

from playwright.async_api import Error as PlaywrightError
from playwright.async_api import Page

from config import (
    BOTAO_ENTRAR_NOME,
    NOME_GRUPO_RAIZ,
    SELECTOR_BTN_TEXT,
    SELECTOR_INPUT_NOVA_LICAO,
    SELECTOR_INPUT_NOVO_GRUPO,
    SELECTOR_LOGIN_EMAIL,
    SELECTOR_LOGIN_SENHA,
    SELECTOR_MENU_DATA_ID,
    SELECTOR_NAME,
    SELECTOR_NAV_LESSONS,
    SELECTOR_TEXTAREA_DESCRICAO,
    TEXTO_ADICIONAR_GRUPO,
    TEXTO_ADICIONAR_LICAO,
    TEXTO_SALVAR,
)


class NavegacaoErro(RuntimeError):
    """Erro de navegação com mensagem amigável para logs."""


async def _aguardar_renderizacao(page: Page, segundos: float = 1.5) -> None:
    """Pequeno delay utilitário para estabilidade de UI dinâmica."""
    await asyncio.sleep(segundos)


async def autenticar_usuario(page: Page, usuario: str, senha: str, logger: logging.Logger) -> None:
    """Faz login automatizado conforme os seletores informados no requisito."""
    logger.info("Iniciando autenticação do usuário...")
    try:
        await page.fill(SELECTOR_LOGIN_EMAIL, usuario)
        await page.fill(SELECTOR_LOGIN_SENHA, senha)
        await page.get_by_role("button", name=BOTAO_ENTRAR_NOME).click()
        await page.wait_for_load_state("networkidle")
    except PlaywrightError as exc:
        raise NavegacaoErro(f"Falha durante autenticação: {exc}") from exc


async def selecionar_waseca_cabinet(page: Page, logger: logging.Logger) -> None:
    """Abre menu lateral de lições e entra em Waseca Cabinet."""
    logger.info("Navegando para Lições > Waseca Cabinet...")
    try:
        await page.click(SELECTOR_NAV_LESSONS)
        await page.click(SELECTOR_MENU_DATA_ID)
        await page.locator("div.name", has_text=NOME_GRUPO_RAIZ).click()
        await page.wait_for_load_state("networkidle")
    except PlaywrightError as exc:
        raise NavegacaoErro(f"Falha ao selecionar Waseca Cabinet: {exc}") from exc


async def abrir_grupo_pai(page: Page, grupo_pai: str, logger: logging.Logger) -> None:
    """Clica no grupo pai (prefixo) usando .name conforme requisito."""
    logger.info("Abrindo grupo pai: %s", grupo_pai)
    try:
        await page.locator(SELECTOR_NAME).filter(has_text=grupo_pai).first.click()
        await _aguardar_renderizacao(page)
    except PlaywrightError as exc:
        raise NavegacaoErro(f"Falha ao abrir grupo pai '{grupo_pai}': {exc}") from exc


async def subgrupo_ja_existe(page: Page, nome_subgrupo: str) -> bool:
    """Valida se subgrupo já está visível na tela atual."""
    locator = page.locator(SELECTOR_NAME).filter(has_text=nome_subgrupo)
    return await locator.count() > 0


async def criar_subgrupo(page: Page, nome_subgrupo: str, logger: logging.Logger) -> bool:
    """Cria subgrupo; se já existir, ignora e continua.

    Retorna True quando criou, False quando detectou duplicidade.
    """
    if await subgrupo_ja_existe(page, nome_subgrupo):
        logger.warning("Subgrupo já existe, ignorando: %s", nome_subgrupo)
        return False

    logger.info("Criando subgrupo: %s", nome_subgrupo)
    try:
        campo_nome = page.locator(SELECTOR_INPUT_NOVO_GRUPO)

        # Conforme requisito: no primeiro cadastro pode ser necessário clicar em "Adicionar grupo".
        if not await campo_nome.is_visible():
            await page.locator(SELECTOR_BTN_TEXT, has_text=TEXTO_ADICIONAR_GRUPO).first.click()

        await campo_nome.fill(nome_subgrupo)
        await page.locator(SELECTOR_BTN_TEXT, has_text=TEXTO_SALVAR).click()
        await _aguardar_renderizacao(page)
        return True
    except PlaywrightError as exc:
        raise NavegacaoErro(f"Falha ao criar subgrupo '{nome_subgrupo}': {exc}") from exc


async def abrir_subgrupo(page: Page, nome_subgrupo: str, logger: logging.Logger) -> None:
    """Abre o subgrupo para cadastrar lições."""
    logger.info("Abrindo subgrupo: %s", nome_subgrupo)
    try:
        await page.locator(SELECTOR_NAME).filter(has_text=nome_subgrupo).first.click()
        await _aguardar_renderizacao(page)
    except PlaywrightError as exc:
        raise NavegacaoErro(f"Falha ao abrir subgrupo '{nome_subgrupo}': {exc}") from exc


async def licao_ja_existe(page: Page, nome_licao: str) -> bool:
    """Valida se lição já aparece na listagem atual."""
    locator = page.locator(SELECTOR_NAME).filter(has_text=nome_licao)
    return await locator.count() > 0


async def criar_licao(page: Page, nome_licao: str, logger: logging.Logger) -> bool:
    """Cria lição; se duplicada, ignora."""
    await _aguardar_renderizacao(page)

    if await licao_ja_existe(page, nome_licao):
        logger.warning("Lição já existe, ignorando: %s", nome_licao)
        return False

    logger.info("Criando lição: %s", nome_licao)
    try:
        input_licao = page.locator(SELECTOR_INPUT_NOVA_LICAO)

        if not await input_licao.is_visible():
            await page.locator(SELECTOR_BTN_TEXT, has_text=TEXTO_ADICIONAR_LICAO).click()

        await input_licao.fill(nome_licao)

        container = page.locator(".add-lesson-or-group-bar")
        await container.get_by_role("button", name="Salvar").click()

        await _aguardar_renderizacao(page)
        return True

    except PlaywrightError as exc:
        raise NavegacaoErro(f"Falha ao criar lição '{nome_licao}': {exc}") from exc


async def abrir_licao(page: Page, nome_licao: str, logger: logging.Logger) -> None:
    """Clica na lição para abrir detalhes/descrição."""
    logger.info("Abrindo lição para descrição: %s", nome_licao)
    try:
        await page.locator(SELECTOR_NAME).filter(has_text=nome_licao).first.click()
        await _aguardar_renderizacao(page)
    except PlaywrightError as exc:
        raise NavegacaoErro(f"Falha ao abrir lição '{nome_licao}': {exc}") from exc


async def cadastrar_descricao_licao(page: Page, descricao: str, logger: logging.Logger) -> None:
    """Apaga descrição existente, preenche nova e salva."""
    logger.info("Atualizando descrição da lição...")
    try:
        textarea = page.locator(SELECTOR_TEXTAREA_DESCRICAO)
        await textarea.click()
        await textarea.fill("")
        await textarea.fill(descricao)

        # sobe para o container da lição em edição
        container = textarea.locator("xpath=ancestor::div[contains(@class, 'line lesson editing')]")

        await container.get_by_role("button", name="Salvar").click()

        await _aguardar_renderizacao(page)

    except PlaywrightError as exc:
        raise NavegacaoErro(f"Falha ao cadastrar descrição da lição: {exc}") from exc


async def voltar_um_nivel(page: Page, nome_licao: str, logger: logging.Logger) -> None:
    """Retorna uma etapa no histórico para continuar o fluxo."""
    logger.debug("Voltando um nível na navegação...")
    try:
        container = page.locator(".line").filter(
            has=page.locator(".name", has_text=nome_licao)
        )

        await container.locator("span.fa-chevron-down").click()

        await _aguardar_renderizacao(page)

    except PlaywrightError as exc:
        raise NavegacaoErro(f"Falha ao voltar um nível: {exc}") from exc
