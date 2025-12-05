import streamlit as st
import pandas as pd
from utils.data_processing import clean_data
from utils.visualization import plot_price_distribution, plot_fuel_type_count

# Cargar los datos
df = pd.read_csv(
    "https://raw.githubusercontent.com/anfagudelogo-tpt/datasets/refs/heads/main/car_price_dataset.csv"
)
df = clean_data(df)

# Título y descripción de la app
st.title("Análisis Descriptivo de Vehículos")
st.write(
    "Esta aplicación permite explorar un dataset de vehículos, proporcionando estadísticas y visualizaciones interactivas."
)

# Mostrar el resumen estadístico
tabla_resumen = df.describe()
st.write("### Resumen Estadístico de los Datos")
st.dataframe(tabla_resumen)

# Generar y mostrar gráficos
fig1 = plot_price_distribution(df)
st.pyplot(fig1)
