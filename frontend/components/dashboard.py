from typing import Any, Tuple

import pandas as pd
import plotly.express as px
import streamlit as st

from logic.indicadores import (
    COLUNA_ABANDONO,
    COLUNA_ANO,
    COLUNA_APROVACAO,
    COLUNA_IDEB,
    COLUNA_MUNICIPIO,
    COLUNA_UF,
    calcular_ideb_por_estado,
    calcular_media,
    filtrar_indicadores,
    normalizar_indicadores,
    obter_opcoes_filtro,
)


def exibir_dashboard(indicadores: pd.DataFrame) -> None:
    dados = normalizar_indicadores(indicadores)
    estado, ano = exibir_filtros(dados)
    filtrados = filtrar_indicadores(dados, estado, ano)

    exibir_metricas(filtrados)
    exibir_graficos(filtrados)
    exibir_tabela(filtrados)


def exibir_filtros(dados: pd.DataFrame) -> Tuple[str, Any]:
    st.sidebar.header("🔍 Filtros de análise")

    estados = ["Todos", *obter_opcoes_filtro(dados, COLUNA_UF)]
    anos = ["Todos", *obter_opcoes_filtro(dados, COLUNA_ANO)]

    estado = st.sidebar.selectbox("Estado (UF)", estados)
    ano = st.sidebar.selectbox("Ano", anos)
    return estado, ano


def exibir_metricas(dados: pd.DataFrame) -> None:
    st.markdown("---")
    col_registros, col_ideb, col_aprovacao = st.columns(3)

    col_registros.metric("Registros exibidos", f"{len(dados):,}".replace(",", "."))
    exibir_media(col_ideb, "Média IDEB (anos iniciais)", dados, COLUNA_IDEB)
    exibir_media(
        col_aprovacao,
        "Taxa média de aprovação",
        dados,
        COLUNA_APROVACAO,
        sufixo="%",
    )
    st.markdown("---")


def exibir_media(
    coluna: Any,
    rotulo: str,
    dados: pd.DataFrame,
    nome_coluna: str,
    sufixo: str = "",
) -> None:
    media = calcular_media(dados, nome_coluna)
    valor = f"{media:.2f}{sufixo}" if media is not None else "—"
    coluna.metric(rotulo, valor)


def exibir_graficos(dados: pd.DataFrame) -> None:
    coluna_ideb, coluna_taxas = st.columns(2)

    with coluna_ideb:
        st.subheader("📈 IDEB médio por estado")
        dados_ideb = calcular_ideb_por_estado(dados)
        if dados_ideb.empty:
            st.info("Não há dados suficientes para exibir o IDEB por estado.")
        else:
            figura = px.bar(
                dados_ideb,
                x=COLUNA_UF,
                y=COLUNA_IDEB,
                color=COLUNA_UF,
                labels={COLUNA_UF: "Estado", COLUNA_IDEB: "Média do IDEB"},
            )
            st.plotly_chart(figura, use_container_width=True)

    with coluna_taxas:
        st.subheader("📉 Aprovação vs. abandono")
        colunas_necessarias = {COLUNA_APROVACAO, COLUNA_ABANDONO, COLUNA_UF}
        if not colunas_necessarias.issubset(dados.columns):
            st.info("A API não forneceu todos os campos necessários para este gráfico.")
            return

        dados_grafico = dados.dropna(
            subset=[COLUNA_APROVACAO, COLUNA_ABANDONO, COLUNA_UF]
        )
        if dados_grafico.empty:
            st.info("Não há dados suficientes para comparar aprovação e abandono.")
            return

        figura = px.scatter(
            dados_grafico,
            x=COLUNA_APROVACAO,
            y=COLUNA_ABANDONO,
            color=COLUNA_UF,
            hover_data=[COLUNA_MUNICIPIO]
            if COLUNA_MUNICIPIO in dados_grafico.columns
            else None,
            labels={
                COLUNA_APROVACAO: "Taxa de aprovação",
                COLUNA_ABANDONO: "Taxa de abandono",
                COLUNA_UF: "Estado",
            },
        )
        st.plotly_chart(figura, use_container_width=True)


def exibir_tabela(dados: pd.DataFrame) -> None:
    st.subheader("📋 Indicadores detalhados")
    if dados.empty:
        st.info("Nenhum registro corresponde aos filtros selecionados.")
        return
    st.dataframe(dados, use_container_width=True, hide_index=True)


def exibir_estado_vazio(mensagem: str) -> None:
    st.info(mensagem)
