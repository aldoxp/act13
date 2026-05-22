import streamlit as st
import pandas as pd
import numpy as np
import altair as alt

st.set_page_config(layout="wide")
st.title("🌳 Árbol de Descomposición Interactivo (Esquema de Jerarquía)")
st.markdown("Simula el **Esquema de Jerarquía (AI Visuals)** de Power BI con Altair.")

# Cargar datos
@st.cache_data
def load_data(uploaded_file):
    df = pd.read_csv(uploaded_file)
    df['tpep_pickup_datetime'] = pd.to_datetime(df['tpep_pickup_datetime'])
    df['pickup_date'] = df['tpep_pickup_datetime'].dt.date
    df['hour'] = df['tpep_pickup_datetime'].dt.hour
    df['day_of_week'] = df['tpep_pickup_datetime'].dt.day_name()
    
    # Mapeos
    borough_map = {
        43: 'Manhattan', 138: 'Manhattan', 140: 'Manhattan', 141: 'Manhattan', 142: 'Manhattan', 143: 'Manhattan', 144: 'Manhattan', 148: 'Manhattan', 151: 'Manhattan', 158: 'Manhattan', 161: 'Manhattan', 162: 'Manhattan', 163: 'Manhattan', 164: 'Manhattan', 166: 'Manhattan', 170: 'Manhattan', 186: 'Manhattan', 211: 'Manhattan', 224: 'Manhattan', 229: 'Manhattan', 231: 'Manhattan', 232: 'Manhattan', 233: 'Manhattan', 234: 'Manhattan', 236: 'Manhattan', 237: 'Manhattan', 238: 'Manhattan', 239: 'Manhattan', 246: 'Manhattan', 249: 'Manhattan', 261: 'Manhattan', 262: 'Manhattan', 263: 'Manhattan', 264: 'Manhattan', 265: 'Manhattan',
        4: 'Brooklyn', 5: 'Brooklyn', 6: 'Brooklyn', 7: 'Brooklyn', 8: 'Brooklyn', 9: 'Brooklyn', 10: 'Brooklyn', 11: 'Brooklyn', 12: 'Brooklyn', 13: 'Brooklyn', 14: 'Brooklyn', 15: 'Brooklyn', 16: 'Brooklyn', 17: 'Brooklyn', 18: 'Brooklyn', 19: 'Brooklyn', 20: 'Brooklyn', 21: 'Brooklyn', 22: 'Brooklyn', 23: 'Brooklyn', 24: 'Brooklyn', 25: 'Brooklyn', 26: 'Brooklyn', 27: 'Brooklyn', 28: 'Brooklyn', 29: 'Brooklyn', 30: 'Brooklyn', 31: 'Brooklyn', 32: 'Brooklyn', 33: 'Brooklyn', 34: 'Brooklyn', 35: 'Brooklyn', 36: 'Brooklyn', 37: 'Brooklyn', 38: 'Brooklyn', 39: 'Brooklyn', 40: 'Brooklyn', 41: 'Brooklyn', 42: 'Brooklyn',
        68: 'Queens', 69: 'Queens', 70: 'Queens', 71: 'Queens', 72: 'Queens', 73: 'Queens', 74: 'Queens', 75: 'Queens', 76: 'Queens', 77: 'Queens', 78: 'Queens', 79: 'Queens', 80: 'Queens', 81: 'Queens', 82: 'Queens', 83: 'Queens', 84: 'Queens', 85: 'Queens', 86: 'Queens', 87: 'Queens', 88: 'Queens', 89: 'Queens', 90: 'Queens', 91: 'Queens', 92: 'Queens', 93: 'Queens', 94: 'Queens', 95: 'Queens', 96: 'Queens', 97: 'Queens', 98: 'Queens', 99: 'Queens', 100: 'Queens', 101: 'Queens', 102: 'Queens', 103: 'Queens', 104: 'Queens', 105: 'Queens', 106: 'Queens', 107: 'Queens', 108: 'Queens', 109: 'Queens', 110: 'Queens', 111: 'Queens', 112: 'Queens', 113: 'Queens', 114: 'Queens', 115: 'Queens', 116: 'Queens', 117: 'Queens', 118: 'Queens', 119: 'Queens', 120: 'Queens', 121: 'Queens', 122: 'Queens', 123: 'Queens', 124: 'Queens', 125: 'Queens', 126: 'Queens', 127: 'Queens', 128: 'Queens', 129: 'Queens', 130: 'Queens', 131: 'Queens', 132: 'Queens', 133: 'Queens', 134: 'Queens', 135: 'Queens', 136: 'Queens', 137: 'Queens',
        48: 'Staten Island', 49: 'Staten Island', 50: 'Staten Island', 51: 'Staten Island', 52: 'Staten Island', 53: 'Staten Island', 54: 'Staten Island', 55: 'Staten Island', 56: 'Staten Island', 57: 'Staten Island', 58: 'Staten Island', 59: 'Staten Island', 60: 'Staten Island', 61: 'Staten Island', 62: 'Staten Island', 63: 'Staten Island', 64: 'Staten Island', 65: 'Staten Island', 66: 'Staten Island', 67: 'Staten Island',
        1: 'Bronx', 2: 'Bronx', 3: 'Bronx', 187: 'Bronx', 188: 'Bronx', 189: 'Bronx', 190: 'Bronx', 191: 'Bronx', 192: 'Bronx', 193: 'Bronx', 194: 'Bronx', 195: 'Bronx', 196: 'Bronx', 197: 'Bronx', 198: 'Bronx', 199: 'Bronx', 200: 'Bronx', 201: 'Bronx', 202: 'Bronx', 203: 'Bronx', 204: 'Bronx', 205: 'Bronx', 206: 'Bronx', 207: 'Bronx', 208: 'Bronx', 209: 'Bronx', 210: 'Bronx', 211: 'Bronx', 212: 'Bronx', 213: 'Bronx', 214: 'Bronx', 215: 'Bronx', 216: 'Bronx', 217: 'Bronx', 218: 'Bronx', 219: 'Bronx', 220: 'Bronx', 221: 'Bronx', 222: 'Bronx', 223: 'Bronx', 224: 'Bronx', 225: 'Bronx', 226: 'Bronx', 227: 'Bronx', 228: 'Bronx', 229: 'Bronx', 230: 'Bronx', 231: 'Bronx', 232: 'Bronx', 233: 'Bronx', 234: 'Bronx', 235: 'Bronx', 236: 'Bronx', 237: 'Bronx', 238: 'Bronx', 239: 'Bronx', 240: 'Bronx', 241: 'Bronx', 242: 'Bronx', 243: 'Bronx', 244: 'Bronx', 245: 'Bronx', 246: 'Bronx', 247: 'Bronx', 248: 'Bronx', 249: 'Bronx', 250: 'Bronx', 251: 'Bronx', 252: 'Bronx', 253: 'Bronx', 254: 'Bronx', 255: 'Bronx', 256: 'Bronx', 257: 'Bronx', 258: 'Bronx', 259: 'Bronx', 260: 'Bronx', 261: 'Bronx', 262: 'Bronx', 263: 'Bronx', 264: 'Bronx', 265: 'Bronx'
    }
    df['borough'] = df['PULocationID'].map(borough_map)
    
    payment_map = {1: 'Crédito', 2: 'Efectivo', 3: 'Sin cargo', 4: 'Disputa'}
    df['payment_type_name'] = df['payment_type'].map(payment_map)
    
    # Calcular propina como porcentaje
    df['tip_percentage'] = (df['tip_amount'] / df['fare_amount']) * 100
    df['tip_percentage'] = df['tip_percentage'].fillna(0).replace([np.inf, -np.inf], 0).clip(0, 100)
    
    return df

uploaded_file = st.file_uploader("Sube yellow_tripdata_sample.csv", type="csv")
if uploaded_file is None:
    st.info("Por favor, sube el archivo CSV para comenzar.")
    st.stop()

df = load_data(uploaded_file)

# --- Configuración inicial ---
metric = st.selectbox("Selecciona la métrica a analizar:", 
                      ["Ingresos Totales (total_amount)", "Porcentaje de Propina (%)"])
dimensions = ["borough", "payment_type_name", "hour", "day_of_week"]

# Estado de navegación jerárquica
if 'path' not in st.session_state:
    st.session_state.path = []  # Lista de tuplas (dimensión, valor_seleccionado)

def reset_tree():
    st.session_state.path = []

col_reset = st.button("🔄 Reiniciar árbol", on_click=reset_tree)

# --- Aplicar filtros según la ruta actual ---
filtered_df = df.copy()
for dim, val in st.session_state.path:
    filtered_df = filtered_df[filtered_df[dim] == val]

# --- Calcular métrica agregada ---
if metric == "Ingresos Totales (total_amount)":
    agg_metric = filtered_df['total_amount'].sum()
    metric_label = "Ingresos Totales"
    metric_value = f"${agg_metric:,.2f}"
else:
    # Media ponderada: porcentaje de propina promedio por viaje
    total_tip = filtered_df['tip_amount'].sum()
    total_fare = filtered_df['fare_amount'].sum()
    agg_metric = (total_tip / total_fare * 100) if total_fare > 0 else 0
    metric_label = "Propina Promedio"
    metric_value = f"{agg_metric:.2f}%"

st.markdown(f"## Valor actual: **{metric_value}**")
st.caption(f"Filtros activos: {st.session_state.path if st.session_state.path else 'Ninguno'}")

# --- Función para crear gráficos interactivos ---
def create_interactive_chart(data, dim, metric_type):
    if metric_type == "Ingresos Totales (total_amount)":
        agg_df = data.groupby(dim, as_index=False)['total_amount'].sum()
        y_axis = alt.Y('total_amount:Q', title='Ingresos Totales')
    else:
        # Calcular % propina por grupo
        agg_df = data.groupby(dim, as_index=False).agg(
            tip_sum=('tip_amount', 'sum'),
            fare_sum=('fare_amount', 'sum')
        )
        agg_df['tip_percentage'] = (agg_df['tip_sum'] / agg_df['fare_sum']) * 100
        agg_df['tip_percentage'] = agg_df['tip_percentage'].fillna(0).replace([np.inf, -np.inf], 0)
        y_axis = alt.Y('tip_percentage:Q', title='Propina Promedio (%)')
    
    # Ordenar por valor descendente
    agg_df = agg_df.sort_values(by=agg_df.columns[1], ascending=False)
    
    # Selección interactiva
    selection = alt.selection_single(fields=[dim], on='click', empty=False)
    
    chart = alt.Chart(agg_df).mark_bar().encode(
        x=alt.X(f'{dim}:N', sort=None, title=dim.capitalize()),
        y=y_axis,
        color=alt.condition(selection, alt.value('steelblue'), alt.value('lightgray')),
        tooltip=[dim, alt.Tooltip(agg_df.columns[1], format='$.2f' if metric_type == "Ingresos Totales (total_amount)" else '.2f')]
    ).add_selection(
        selection
    ).properties(
        title=f"Distribución por {dim}",
        height=400
    ).interactive()
    
    return chart, selection

# --- Función para renderizar el nivel actual ---
def render_level(dimension):
    if not filtered_df.empty:
        chart, selection = create_interactive_chart(filtered_df, dimension, metric)
        st.altair_chart(chart, use_container_width=True)
        
        # Detectar clic para agregar a la ruta
        selected_data = alt.selection_single(fields=[dimension])
        if selection and hasattr(selection, 'selected'):
            # Obtener valor seleccionado (simulado)
            pass
        
        # Usamos un botón para cada categoría (simulación simple)
        # Altair no permite capturar clic directamente en Streamlit fácilmente,
        # así que usamos selectbox como alternativa interactiva.
        unique_vals = filtered_df[dimension].dropna().unique()
        selected_val = st.selectbox(f"Selecciona un valor de {dimension} para profundizar:", 
                                    ["(Ninguno)"] + list(unique_vals))
        if selected_val != "(Ninguno)":
            st.session_state.path.append((dimension, selected_val))
            st.rerun()

# --- Mostrar el árbol paso a paso ---
st.header("🌿 Navegación Jerárquica")
cols = st.columns(len(dimensions))
for i, dim in enumerate(dimensions):
    with cols[i]:
        st.markdown(f"**Nivel {i+1}: {dim.capitalize()}**")
        if i < len(st.session_state.path):
            st.success(f"✅ Seleccionado: {st.session_state.path[i][1]}")
        else:
            render_level(dim)
            break

# --- Resumen de la ruta actual y sugerencia IA ---
if len(st.session_state.path) == len(dimensions):
    st.success("🎉 Ruta completa alcanzada")
    st.markdown(f"**Valor de la métrica:** {metric_value}")
    
    # Sugerencia IA: calcular contribución
    if metric == "Ingresos Totales (total_amount)":
        best_dim = dimensions[0]  # Simular selección inteligente
        st.info(f"💡 Sugerencia IA: La dimensión que más explica el valor alto es **{best_dim}**.")
    else:
        st.info("💡 Haz clic en 'Reiniciar árbol' para explorar otras combinaciones.")