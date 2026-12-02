import streamlit as st

from components.dashboard import exibir_dashboard, exibir_estado_vazio
from services.indicadores_api import ErroApiIndicadores, buscar_indicadores


@st.cache_data(ttl=60, show_spinner=False)
def carregar_indicadores():
    return buscar_indicadores()


def main():
    st.set_page_config(
        page_title="Dashboard de Indicadores Educacionais",
        page_icon="📊",
        layout="wide",
    )
    st.title("📊 Dashboard de Indicadores Educacionais")
    st.markdown(
        "Explore indicadores educacionais por estado e ano, "
        "com dados fornecidos pela API."
    )

    if st.sidebar.button("Atualizar dados", use_container_width=True):
        carregar_indicadores.clear()

    try:
        with st.spinner("Carregando indicadores..."):
            indicadores = carregar_indicadores()
    except ErroApiIndicadores as erro:
        st.error(str(erro))
        st.info(
            "Verifique se a API Spring Boot está em execução e se "
            "`FRONTEND_API_URL` aponta para o endereço correto."
        )
        return

    if indicadores.empty:
        exibir_estado_vazio("A API está acessível, mas ainda não há indicadores cadastrados.")
        return

    exibir_dashboard(indicadores)


if __name__ == "__main__":
    main()
