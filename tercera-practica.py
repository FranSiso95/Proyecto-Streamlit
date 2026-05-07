import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import time


@st.cache_data
def get_df(low_limit, high_limit, x_size, y_size):
    stime = time.time()

    df = pd.DataFrame(
        np.random.randint(
            low=low_limit,
            high=high_limit,
            size=(x_size, y_size)
        ),
        columns=[f"Col {i}" for i in range(y_size)]
    )

    compute_time = time.time() - stime

    return df, compute_time


if 'df' not in st.session_state:
    st.session_state['df'] = pd.DataFrame()


s = st.sidebar.chat_input("¡Hola! ¿En qué puedo ayudarte hoy?")
if s:
    st.sidebar.warning(s)


def page1():
    st.image("./img/logo_fran.png", width=200)
    st.title("Primera práctica de Streamlit Basics")
    st.markdown("Esto es un **Markdown** e iconos 😎")


def page2():
    st.title("DataFrame App")

    empty_widget = st.empty()

    # Valores por defecto
    low_limit = 0
    high_limit = 100
    x_size = 10
    y_size = 5

    with st.expander("Generar nuevo DataFrame"):
        col1, col2 = st.columns([1, 2])

        with col1:
            with st.form("generate_form"):
                st.markdown("**Configuración:**")

                low_limit = st.slider(
                    "Low Limit", -1000, 1000, -10
                )

                high_limit = st.slider(
                    "High Limit", -1000, 1000, 10
                )

                x_size = st.number_input(
                    "Filas", min_value=1, value=10
                )

                y_size = st.number_input(
                    "Columnas", min_value=1, value=5
                )

                submitted = st.form_submit_button("Generar tabla")

        with col2:
            if submitted:
                with st.spinner("Generando tabla..."):
                    df, compute_time = get_df(
                        low_limit, high_limit, x_size, y_size
                    )

                    st.session_state['df'] = df

                    empty_widget.success("Tabla generada")
                    st.write(df)
                    st.info(f"Tiempo: {compute_time:.4f} s")

                    st.download_button(
                        label="Descargar CSV",
                        data=st.session_state['df'].to_csv(index=False),
                        file_name="tabla.csv"
                    )

    

    if not st.session_state['df'].empty:
        df = st.session_state['df']

        df_max = df.max().max()
        df_min = df.min().min()
        df_mean = df.mean().mean()

    with st.expander("Métricas"):
            metric_selection = st.multiselect(
                "Seleccionar métricas",
                ["Valor máximo", "Valor mínimo", "Valor promedio"]
            )

    if "Valor máximo" in metric_selection:
        st.metric(
            "Valor máximo",
            df_max,
            delta = "Max",
            delta_color = "normal",
            help = "El valor máximo del DataFrame",
        )

    if "Valor mínimo" in metric_selection:
        st.metric(
            "Valor mínimo",
            df_min,
            delta = "Min",
            delta_color = "inverse",
            delta_arrow = "down",
            help = "El valor mínimo del DataFrame",
        )
    if "Valor promedio" in metric_selection:
        st.metric(
            "Valor promedio",
            df_mean,
            delta = "Mean",
            delta_color = "off",
            delta_arrow = "off",
            help = "El valor promedio del DataFrame",
        )

    with st.expander("Gráficos"):

            colorscale = st.selectbox(
                "Colores",
                ["Viridis", "Cividis", "Plasma", "Inferno", "Magma"]
            )

            tab1, tab2, tab3 = st.tabs(["Contorno", "Heatmap", "3D"])

            df = st.session_state['df']

            with tab1:
                fig = plt.figure()
                contour = plt.contour(df, cmap=colorscale.lower())
                plt.colorbar(contour)
                st.pyplot(fig)

            with tab2:
                fig = go.Figure(
                    data=go.Contour(
                        z=df,
                        colorscale=colorscale
                    )
                )
                st.plotly_chart(fig)

            with tab3:
                fig = go.Figure(
                    data=go.Surface(
                        z=df,
                        colorscale=colorscale
                    )
                )
                st.plotly_chart(fig)

pg = st.navigation(
    {
        "Home": [st.Page(page1, title="Intro", icon="🔥")],
        "DataFrame": [st.Page(page2, title="Data Page", icon="📈")],
    }
)

pg.run()