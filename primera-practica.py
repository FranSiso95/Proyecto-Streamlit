import streamlit as st
import pandas as pd 

st.write("¡Hola, mundo! Esta es mi primera práctica con Streamlit.")

x = st.slider('Selecciona un número', 0, 1000)
st.write(x, 'al cuadrado es', x * x)

mitexto = st.text_input("Escribe tu nombre:", key="name")
st.write(mitexto)

st.write("Esta es mi primer tabla con Streamlit:")
df = pd.DataFrame({
    'Primer Columna': [1, 2, 3, 4], 
    'Segunda Columna': [10, 20, 30, 40],
})
st.write(df)