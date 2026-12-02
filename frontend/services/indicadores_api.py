import os

import pandas as pd
import requests


URL_PADRAO = "http://localhost:8080/api/indicadores"
TEMPO_LIMITE_SEGUNDOS = 10


class ErroApiIndicadores(Exception):
    """Falha ao consultar ou interpretar a resposta da API de indicadores."""


def buscar_indicadores() -> pd.DataFrame:
    url = os.getenv("FRONTEND_API_URL", URL_PADRAO)

    try:
        resposta = requests.get(url, timeout=TEMPO_LIMITE_SEGUNDOS)
        resposta.raise_for_status()
    except requests.exceptions.Timeout as erro:
        raise ErroApiIndicadores(
            f"A API demorou mais de {TEMPO_LIMITE_SEGUNDOS} segundos para responder."
        ) from erro
    except requests.exceptions.HTTPError as erro:
        codigo = erro.response.status_code if erro.response is not None else "desconhecido"
        if codigo >= 500:
            detalhe = "O servidor encontrou um erro."
        else:
            detalhe = "A solicitação foi rejeitada pela API."
        raise ErroApiIndicadores(
            f"{detalhe} (HTTP {codigo}) ao consultar os indicadores."
        ) from erro
    except requests.exceptions.ConnectionError as erro:
        raise ErroApiIndicadores(
            f"Não foi possível conectar à API em {url}. Confirme se o backend está ativo."
        ) from erro
    except requests.exceptions.RequestException as erro:
        raise ErroApiIndicadores(
            f"Falha na comunicação com a API em {url}: {erro}"
        ) from erro

    try:
        dados = resposta.json()
    except ValueError as erro:
        raise ErroApiIndicadores("A API retornou uma resposta que não contém JSON válido.") from erro

    if not isinstance(dados, list) or any(not isinstance(item, dict) for item in dados):
        raise ErroApiIndicadores(
            "A resposta da API tem formato inesperado; era esperada uma lista de indicadores."
        )

    return pd.DataFrame(dados)
