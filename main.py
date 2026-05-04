"""Orquestrador principal da automação Transparent Classroom.

Fluxo escolhido (requisito):
1) Criar/abrir subgrupo.
2) Imediatamente cadastrar lições + descrições desse subgrupo.
3) Ignorar duplicatas e seguir a execução.
"""

from __future__ import annotations

import asyncio
import logging
from datetime import datetime

from playwright.async_api import TimeoutError as PlaywrightTimeoutError
from playwright.async_api import async_playwright

from config import (
    ARQUIVO_EXCEL,
    DEFAULT_TIMEOUT_MS,
    HEADLESS,
    LOAD_TIMEOUT_MS,
    PASTA_LOGS,
    SENHA,
    SLOW_MO_MS,
    URL_SITE,
    USUARIO,
)
from etl import Licao, carregar_hierarquia
from navegacao import (
    NavegacaoErro,
    abrir_grupo_pai,
    abrir_licao,
    abrir_subgrupo,
    autenticar_usuario,
    cadastrar_descricao_licao,
    criar_licao,
    criar_subgrupo,
    selecionar_waseca_cabinet,
    voltar_um_nivel,
)


def configurar_logger() -> logging.Logger:
    """Configura logger em arquivo com timestamp + saída no console."""
    PASTA_LOGS.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    arquivo_log = PASTA_LOGS / f"execucao_{timestamp}.log"

    logger = logging.getLogger("transparent_classroom_automation")
    logger.setLevel(logging.DEBUG)
    logger.handlers.clear()

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    file_handler = logging.FileHandler(arquivo_log, encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    logger.info("Log inicializado em: %s", arquivo_log)
    return logger


async def processar_subgrupo(
    page,
    grupo_pai: str,
    nome_subgrupo: str,
    licoes: list[Licao],
    logger: logging.Logger,
) -> None:
    """Processa um subgrupo e suas lições com tratamento robusto de erros."""
    try:
        # Cria, mas se já existir continua (ignorando duplicata)
        await criar_subgrupo(page, nome_subgrupo, logger)

        # Mesmo quando já existe, entra no subgrupo para garantir cadastro das lições faltantes
        await abrir_subgrupo(page, nome_subgrupo, logger)

        for licao in licoes:
            try:
                criada = await criar_licao(page, licao.nome, logger)
                if not criada:
                    logger.info("Lição duplicada ignorada: %s", licao.nome)
                    continue

                await abrir_licao(page, licao.nome, logger)
                await cadastrar_descricao_licao(page, licao.descricao, logger)

                # Retorna da visão da lição para a listagem de lições no subgrupo
                #await voltar_um_nivel(page, logger)

            except NavegacaoErro as exc:
                logger.exception(
                    "Erro ao processar lição '%s' do subgrupo '%s': %s",
                    licao.nome,
                    nome_subgrupo,
                    exc,
                )
                continue

        # Retorna da visão do subgrupo para listagem dentro do grupo pai
        await voltar_um_nivel(page, nome_subgrupo, logger)

    except NavegacaoErro as exc:
        logger.exception(
            "Erro ao processar subgrupo '%s' em '%s': %s",
            nome_subgrupo,
            grupo_pai,
            exc,
        )


async def executar() -> None:
    """Execução principal do robô."""
    logger = configurar_logger()

    logger.info("Carregando hierarquia do Excel: %s", ARQUIVO_EXCEL)
    hierarquia = carregar_hierarquia(ARQUIVO_EXCEL)
    logger.info("Total de grupos pai encontrados: %d", len(hierarquia))

    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch(headless=HEADLESS, slow_mo=SLOW_MO_MS)
        context = await browser.new_context()
        page = await context.new_page()

        page.set_default_timeout(DEFAULT_TIMEOUT_MS)

        try:
            logger.info("Abrindo URL: %s", URL_SITE)
            await page.goto(URL_SITE, wait_until="load", timeout=LOAD_TIMEOUT_MS)

            await autenticar_usuario(page, USUARIO, SENHA, logger)
            await selecionar_waseca_cabinet(page, logger)

            for grupo_pai, subgrupos in hierarquia.items():
                logger.info("=== Processando grupo pai: %s ===", grupo_pai)

                # Reabre Waseca Cabinet para garantir estado consistente entre grupos
                #await selecionar_waseca_cabinet(page, logger)
                await abrir_grupo_pai(page, grupo_pai, logger)

                for nome_subgrupo, licoes in subgrupos.items():
                    await processar_subgrupo(page, grupo_pai, nome_subgrupo, licoes, logger)

                # Volta para raiz (Waseca Cabinet)
                #await voltar_um_nivel(page, logger)

            logger.info("Execução concluída com sucesso.")

        except (NavegacaoErro, PlaywrightTimeoutError, Exception) as exc:
            logger.exception("Falha geral na execução da automação: %s", exc)
            raise
        finally:
            await context.close()
            await browser.close()


if __name__ == "__main__":
    asyncio.run(executar())
