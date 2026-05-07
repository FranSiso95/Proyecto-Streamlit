import streamlit as st
import pandas as pd
import copy
import plotly.express as px
from titanic_ai_model import get_model

def clean_data(df):
    survived_dict = {0: "No", 1: "Si"}
    pclass_dict = {1: "1° Clase", 2: "2° Clase", 3: "3° Clase"}
    sex_dict = {"male": "Masculino", "female": "Femenino"} 
    embarked_dict = {"C": "Cherbourg", "Q": "Queenstown", "S": "Southampton"}

    df.replace({"Survived": survived_dict}, inplace=True)
    df.replace({"Pclass": pclass_dict}, inplace=True)
    df.replace({"Sex": sex_dict}, inplace=True)
    df.replace({"Embarked": embarked_dict}, inplace=True)

    df.dropna(subset=["Fare"], inplace=True)
    df.dropna(subset=["Age"], inplace=True)
    df.dropna(subset=["Embarked"], inplace=True)

    df["Count"] = 1

    return df


@st.cache_data
def get_data(url_s3):    
    df = pd.read_csv(url_s3)
    df = clean_data(df)
    return df

@st.cache_data
def get_values(column):
    return sorted(st.session_state["df"][column].unique())

def update_df():
    st.session_state["df_fil"] = st.session_state["df"][         
        (st.session_state["df"]["Survived"].isin(st.session_state["Survived"])) &
        (st.session_state["df"]["Pclass"].isin(st.session_state["Pclass"])) &
        (st.session_state["df"]["Sex"].isin(st.session_state["Sex"])) &
        (st.session_state["df"]["Embarked"].isin(st.session_state["Embarked"])) &
        (st.session_state["df"]["Age"].between(st.session_state["Age"][0], st.session_state["Age"][1])) &
        (st.session_state["df"]["SibSp"].between(st.session_state["SibSp"][0], st.session_state["SibSp"][1])) &
        (st.session_state["df"]["Parch"].between(st.session_state["Parch"][0], st.session_state["Parch"][1])) &
        (st.session_state["df"]["Fare"].between(st.session_state["Fare"][0], st.session_state["Fare"][1]))
    ]


def generate_plot(var1, var2, var3, color_var, num_var, plot_type):

    if plot_type == "Gráfico de Barras":

        fig = px.bar(
            st.session_state["df_fil"],
            x=var1,
            y=num_var,
            color=color_var,           
        )

    elif plot_type == "Gráfico de Pastel":
        fig = px.pie(
            st.session_state["df_fil"],
            names=var1,
            values=num_var,          
        )

    elif plot_type == "Gráfico de Dispersión":
        fig = px.scatter(
            st.session_state["df_fil"],
            x=var1,
            y=var2,
            color=color_var,
            size=num_var
        )

    elif plot_type == "Gráfico de Calor":
        fig = px.density_heatmap(
            st.session_state["df_fil"],
            x=var1,
            y=var2,
            z=num_var,
            text_auto=True,
        )

    elif plot_type == "Mapa de Arbol":
        fig = px.treemap(
            st.session_state["df_fil"],
            path=[var1, var2, var3],
            values=num_var,
            color=color_var
        )

    return fig


st.set_page_config(
    page_title="Titanic", 
    page_icon="🚢",
    layout="wide",
    initial_sidebar_state="expanded",
)

if "df" not in st.session_state:
    st.session_state["df"] = pd.DataFrame()

if "df_fil" not in st.session_state:
    st.session_state["df_fil"] = pd.DataFrame()

st.title("Titanic Datos De Los Pasajeros.")

url_s3="http://s3.amazonaws.com/assets.datacamp.com/course/Kaggle/train.csv"
st.session_state["df"] = get_data(url_s3)

def page_1():
    st.header("📊 Datos De Los Pasajeros")
    st.subheader("Referencia De Los Datos")
    st.markdown(
        open(r"./html_table_description.html").read(),
        unsafe_allow_html=True,
        )
    with st.expander("Mostrar Datos De Los Pasajeros"):
        st.write(st.session_state["df"])

    with st.expander("Descripción De Los Datos"):
        st.write(st.session_state["df"].describe())

def page_2():

    if st.session_state["df_fil"].empty:
        st.session_state["df_fil"] = copy.copy(st.session_state["df"])

    st.header("📈 Análisis De Los Datos")

    col_plot_1, col_plot_2 = st.columns([5, 1])

    with col_plot_1:
        fig_plot =  st.empty()

    with col_plot_2:
        plot_type = st.selectbox(
            "Selecciona el tipo de gráfico:",
            options=["Gráfico de Barras", "Gráfico de Pastel", "Gráfico de Dispersión", "Gráfico de Calor", "Mapa de Arbol"]
        )

        var1 = st.selectbox(
            "Selecciona la primera variable:",
            options = st.session_state["df_fil"].columns
        )

        num_var = st.selectbox(
            "Selecciona la variable numérica para el gráfico:",
            options = ["Count", "Age", "SibSp", "Parch", "Fare"]
        )

        color_var = st.selectbox(
            "Selecciona la variable para el color:",
            options= st.session_state["df_fil"].columns,
        )

        var2 = st.selectbox(
            "Selecciona la segunda variable:",
            options = st.session_state["df_fil"].columns
        )

        var3 = st.selectbox(
            "Selecciona la tercera variable:",
            options = st.session_state["df_fil"].columns
        )


    with st.expander("Filtros"):

        with st.form("form_filtros"):

            col_fil_1, col_fil_2 = st.columns([1, 1])

            with col_fil_1:
                surv_values = get_values("Survived")     
                sel_surv = st.multiselect(
                    "Selecciona la supervivencia:",
                    options = surv_values,
                    help = "Sobrevivientes Si o No",
                    default = surv_values,
                    key = "Survived"
                )

                pclass_values = get_values("Pclass")     
                sel_pclass = st.multiselect(
                    "Selecciona la clase del pasajero:",
                    options = pclass_values,
                    help = "Clase del pasajero",
                    default = pclass_values,
                    key = "Pclass"
                )

                sex_values = get_values("Sex")     
                sel_sex = st.multiselect(
                    "Selecciona el sexo:",
                    options = sex_values,
                    help = "Sexo del pasajero",
                    default = sex_values,
                    key = "Sex"
                )

                embark_values = get_values("Embarked")     
                sel_emb = st.multiselect(
                    "Selecciona el puerto de embarque:",
                    options = embark_values,
                    help = "Puerto de embarque",
                    default = embark_values,
                    key = "Embarked"
                )

            with col_fil_2:
                
                age_values = get_values("Age")
                sel_age = st.slider(
                    "Selecciona el rango de edad:",
                    min_value = min(age_values),
                    max_value = max(age_values),
                    value = [min(age_values), max(age_values)],            
                    key = "Age"
                )

                sibsp_values = get_values("SibSp")
                sel_sibsp = st.slider(
                    "Selecciona el rango de hermanos/esposos a bordo:",
                    min_value = min(sibsp_values),
                    max_value = max(sibsp_values),
                    value = [min(sibsp_values), max(sibsp_values)],
                    key = "SibSp"
                )

                parch_values = get_values("Parch")
                sel_parch = st.slider(
                    "Selecciona el rango de padres/hijos a bordo:",
                    min_value = min(parch_values),
                    max_value = max(parch_values),
                    value = [min(parch_values), max(parch_values)],
                    key = "Parch"
                )

                fare_values = get_values("Fare")
                sel_fare = st.slider(
                    "Selecciona el rango de tarifas:",
                    min_value = min(fare_values),
                    max_value = max(fare_values),
                    value = [min(fare_values), max(fare_values)],
                    key = "Fare"
                )

                submit = st.form_submit_button("Aplicar Filtros")

        if submit:
            update_df()     


    fig = generate_plot(var1, var2, var3, color_var, num_var, plot_type)
    fig_plot.write(fig)

    

def page_3():

    st.header("🤖 Inteligencia Artificial")

    model = get_model()

    st.write("Modelo de Inteligencia Artificial entrenado y listo para hacer predicciones.")
    st.write("Completa los datos del pasajero para predecir si sobreviviría o no.")

    st.divider()

    with st.form("prediction_form"):

        col1, col2 = st.columns(2)

        with col1:

            pclass = st.selectbox(
                "Clase del pasajero",
                options=[1, 2, 3]
            )

            sex = st.selectbox(
                "Sexo",
                options=["male", "female"],
                format_func=lambda x: "Masculino" if x == "male" else "Femenino"
            )

            age = st.slider(
                "Edad",
                min_value=0,
                max_value=100,
                value=25
            )

            sibsp = st.number_input(
                "Hermanos/Esposos a bordo",
                min_value=0,
                max_value=10,
                value=0
            )

        with col2:

            parch = st.number_input(
                "Padres/Hijos a bordo",
                min_value=0,
                max_value=10,
                value=0
            )

            fare = st.number_input(
                "Tarifa del ticket",
                min_value=0.0,
                value=50.0
            )

            embarked = st.selectbox(
                "Puerto de embarque",
                options=["C", "Q", "S"],
                format_func=lambda x:
                    "Cherbourg" if x == "C"
                    else "Queenstown" if x == "Q"
                    else "Southampton"
            )

        submit = st.form_submit_button("🔮 Realizar Predicción")

    if submit:

        # ===== CONVERSIÓN DE VARIABLES =====

        sex = 0 if sex == "male" else 1

        embarked_map = {
            "C": 0,
            "Q": 1,
            "S": 2
        }

        embarked = embarked_map[embarked]

        # ===== DATAFRAME PARA EL MODELO =====

        data = pd.DataFrame({
            "pclass": [pclass],
            "age": [age],
            "sibsp": [sibsp],
            "parch": [parch],
            "fare": [fare],

            # male -> 1 / female -> 0
            "sex_male": [1 if sex == "male" else 0],

            # One Hot Encoding
            "embarked_Q": [1 if embarked == "Q" else 0],
            "embarked_S": [1 if embarked == "S" else 0],
        })

        # ===== PREDICCIÓN =====

        prediction = model.predict(data)[0]

        probability = model.predict_proba(data)[0]

        st.divider()

        st.subheader("📊 Resultado de la Predicción")

        if prediction == 1:

            st.success("✅ El pasajero probablemente sobreviviría.")

        else:

            st.error("❌ El pasajero probablemente no sobreviviría.")

        st.write(f"Probabilidad de NO sobrevivir: {probability[0]:.2%}")
        st.write(f"Probabilidad de sobrevivir: {probability[1]:.2%}")

        st.progress(float(probability[1]))     
        

pg = st.navigation(
    {"D&A": [
        st.Page(page_1, title="Datos De Los Pasajeros", icon="📊"),
        st.Page(page_2, title="Análisis De Los Datos", icon="📈"),
    ],
     "AI": [
        st.Page(page_3, title="Inteligencia Artificial", icon="🤖"),
     ]}
)
pg.run()
