"""ETL da planilha de lições para estrutura hierárquica de automação."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List

import pandas as pd


@dataclass(frozen=True)
class Licao:
    """Representa uma lição com nome e descrição."""

    nome: str
    descricao: str


def extrair_prefixo_grupo(nome_grupo: str) -> str:
    """Extrai o prefixo do grupo (texto antes do primeiro espaço)."""
    if not isinstance(nome_grupo, str) or not nome_grupo.strip():
        raise ValueError(f"Nome de grupo inválido para extração de prefixo: {nome_grupo!r}")

    return nome_grupo.strip().split(" ", 1)[0]


def _normalizar_colunas(df: pd.DataFrame) -> pd.DataFrame:
    """Normaliza nomes de colunas para evitar variações de caixa/acentuação mínima."""
    rename_map = {}
    for col in df.columns:
        normalized = col.strip().lower()
        if normalized == "grupo":
            rename_map[col] = "Grupo"
        elif normalized in {"nome licao", "nome lição"}:
            rename_map[col] = "Nome licao"
        elif normalized in {"descricao licao", "descrição licao", "descricao lição", "descrição lição"}:
            rename_map[col] = "Descricao licao"

    return df.rename(columns=rename_map)


def carregar_dados_excel(caminho_excel: Path) -> pd.DataFrame:
    """Lê e valida a planilha de entrada."""
    if not caminho_excel.exists():
        raise FileNotFoundError(f"Arquivo Excel não encontrado: {caminho_excel}")

    df = pd.read_excel(caminho_excel)
    df = _normalizar_colunas(df)

    colunas_obrigatorias = {"Grupo", "Nome licao", "Descricao licao"}
    faltantes = colunas_obrigatorias - set(df.columns)
    if faltantes:
        raise ValueError(f"Colunas obrigatórias ausentes no Excel: {sorted(faltantes)}")

    # Remove linhas completamente vazias e normaliza texto
    df = df.dropna(how="all").copy()
    for col in ["Grupo", "Nome licao", "Descricao licao"]:
        df[col] = df[col].fillna("").astype(str).str.strip()

    # Mantém somente linhas que têm ao menos grupo e nome da lição
    df = df[(df["Grupo"] != "") & (df["Nome licao"] != "")]

    return df


def construir_hierarquia(df: pd.DataFrame) -> Dict[str, Dict[str, List[Licao]]]:
    """Monta estrutura: grupo_pai(prefixo) -> subgrupo -> lista de lições."""
    hierarquia: Dict[str, Dict[str, List[Licao]]] = {}

    # deduplicação de lições por (grupo, nome lição)
    df_distinto = df.drop_duplicates(subset=["Grupo", "Nome licao"], keep="first")

    for _, row in df_distinto.iterrows():
        grupo = row["Grupo"]
        nome_licao = row["Nome licao"]
        descricao = row["Descricao licao"]

        grupo_pai = extrair_prefixo_grupo(grupo)

        hierarquia.setdefault(grupo_pai, {})
        hierarquia[grupo_pai].setdefault(grupo, [])
        hierarquia[grupo_pai][grupo].append(Licao(nome=nome_licao, descricao=descricao))

    return hierarquia


def carregar_hierarquia(caminho_excel: Path) -> Dict[str, Dict[str, List[Licao]]]:
    """Função de alto nível para ler Excel e devolver hierarquia pronta para automação."""
    df = carregar_dados_excel(caminho_excel)
    return construir_hierarquia(df)
