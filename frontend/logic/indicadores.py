from typing import Any, List, Optional

import pandas as pd


COLUNA_UF = "siglaUf"
COLUNA_ANO = "ano"
COLUNA_IDEB = "anosIniciaisIdeb"
COLUNA_APROVACAO = "taxaAprovacao"
COLUNA_ABANDONO = "taxaAbandono"
COLUNA_MUNICIPIO = "nomeMunicipio"
COLUNAS_NUMERICAS = (COLUNA_ANO, COLUNA_IDEB, COLUNA_APROVACAO, COLUNA_ABANDONO)


def normalizar_indicadores(dados: pd.DataFrame) -> pd.DataFrame:
    normalizados = dados.copy()
    for coluna in COLUNAS_NUMERICAS:
        if coluna in normalizados.columns:
            normalizados[coluna] = pd.to_numeric(normalizados[coluna], errors="coerce")
    return normalizados


def obter_opcoes_filtro(dados: pd.DataFrame, coluna: str) -> List[Any]:
    if coluna not in dados.columns:
        return []
    valores = dados[coluna].dropna().unique().tolist()
    return sorted(valores, key=str)


def filtrar_indicadores(
    dados: pd.DataFrame,
    estado: str = "Todos",
    ano: Any = "Todos",
) -> pd.DataFrame:
    filtrados = dados
    if estado != "Todos" and COLUNA_UF in filtrados.columns:
        filtrados = filtrados[filtrados[COLUNA_UF] == estado]
    if ano != "Todos" and COLUNA_ANO in filtrados.columns:
        filtrados = filtrados[filtrados[COLUNA_ANO] == ano]
    return filtrados


def calcular_media(dados: pd.DataFrame, coluna: str) -> Optional[float]:
    if coluna not in dados.columns:
        return None
    media = dados[coluna].mean()
    return None if pd.isna(media) else float(media)


def calcular_ideb_por_estado(dados: pd.DataFrame) -> pd.DataFrame:
    if COLUNA_UF not in dados.columns or COLUNA_IDEB not in dados.columns:
        return pd.DataFrame()
    return (
        dados.groupby(COLUNA_UF, as_index=False)[COLUNA_IDEB]
        .mean()
        .dropna(subset=[COLUNA_IDEB])
    )
