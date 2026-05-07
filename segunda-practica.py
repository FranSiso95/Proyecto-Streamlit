import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.graph_objects as go

def get_df(low_limit, high_limit, x_size, y_size):
    df = pd.DataFrame(
        np.random.randint(
            low = low_limit,
            high= high_limit,
            size=(x_size, y_size)
        ),

        columns = ("Col %d" % i for i in range(y_size))
    )
    return df
        
s = st.sidebar.chat_input(placeholder="¡Hola! ¿En qué puedo ayudarte hoy?")
if s:
    st.sidebar.warning(s)

st.image("./img/logo_fran.png", width=200)
st.title("Primera práctica de Streamlit Basics")
st.markdown("Esto es un **Markdown** e iconos :sunglasses:")

empty_widget = st.empty()

st.markdown("**Esta es una tabla con datos aleatorios:**")

if "df" not in st.session_state:
    st.session_state["df"] = get_df()

generate_df = st.checkbox("Generar nueva tabla")
with st.expander("DataFrame original"):
    col1, col2 = st.columns([1, 2])

    with col1:
        st.markdown("**Selecciona los límites para generar la tabla:**")
        low_limit= st.slider(
            label = "Low Limit",
            min_value = -1000,
            max_value = 1000,
            value = -10,
            step = 1,
        )

        high_limit = st.slider(
            label = "High Limit",
            min_value = -1000,
            max_value = 1000,
            value = 10,
            step = 1,
        )

        x_size = st.number_input(
            label = "Número de filas",
            min_value = 1,
            max_value = 10**9,
            value = 10,
            step = 1,
        )

        y_size = st.number_input(
            label = "Número de columnas",
            min_value = 1,
            max_value = 10**9,
            value = 10,
            step = 1,
        )

    df = st.session_state.df
    with col2:
        if generate_df:
            with st.spinner("Generando tabla..."):
                st.session_state.df = get_df(low_limit, high_limit, x_size, y_size)
                df = st.session_state.df
                empty_widget.write("Tabla nueva generada.") 
                st.write(df)
                st.success("¡Tabla generada con éxito!")

    dowload_df = st.download_button(
        label="Descargar tabla como CSV",
        data= df.to_csv(),
        file_name="tabla.csv"
    )


df_max= df.max().max()
df_min = df.min().min()
df_mean = df.mean().mean()

with st.expander("Métricas del DataFrame"):
    metric_selection = st.multiselect(
            label = "Selecciona las métricas a mostrar",
            options = ["Valor máximo", "Valor mínimo", "Valor promedio"],
            default = [],
            placeholder = "Selecciona una opción",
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

with st.expander("Gráficos del DataFrame"):    
    
    colorscale = st.selectbox(
            label = "Selecciona la escala de colores para el gráfico",
            options = ["Viridis", "Cividis", "Plasma", "Inferno", "Magma"],
        )
    
    tab1, tab2, tab3 = st.tabs(["Contorno", "Superficie", "3D"])

    with tab1:
        fig = plt.figure()
        contour = plt.contour(
            df,
            cmap = colorscale.lower()
            )    
        plt.colorbar(contour)
        st.pyplot(fig)

    with tab2:
        fig = go.Figure(
            data = 
            go.Contour(
                z = df,
            colorscale = colorscale,
        ))
        st.plotly_chart(fig)

    with tab3:
        fig = go.Figure(
            data = 
            go.Surface(
                z = df,
            colorscale = colorscale,
        ))
        st.plotly_chart(fig)