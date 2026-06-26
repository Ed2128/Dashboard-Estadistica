import streamlit as st
import pandas as pd
import plotly.express as px
from scipy.stats import chi2_contingency, pearsonr
import statsmodels.api as sm
import scipy.stats as stats
import numpy as np

# Configuración inicial de la página
st.set_page_config(page_title="Dashboard Monopatines", layout="wide")

# ==========================================
# BARRA LATERAL (SIDEBAR) Y CARGA DE DATOS
# ==========================================
st.sidebar.title("⚙️ Panel de Control")
st.sidebar.write("Actualización de métricas semanales.")

# Widget para subir el archivo CSV
archivo_subido = st.sidebar.file_uploader("Sube el archivo de la nueva semana (CSV)", type=["csv"])

# Función avanzada para cargar los datos (con datos de muestra por defecto)
@st.cache_data
def cargar_datos(archivo_usuario):
    if archivo_usuario is not None:
        return pd.read_csv(archivo_usuario)
    
    # Si el usuario no subió nada, intentamos cargar el archivo local por defecto
    try:
        return pd.read_csv("datos_monopatines.csv")
    except FileNotFoundError:
        return None

df = cargar_datos(archivo_subido)

# Mensaje dinámico en el sidebar según el origen de los datos
if archivo_subido is not None:
    st.sidebar.success("✅ Visualizando: Archivo personalizado.")
elif df is not None:
    st.sidebar.info("💡 Visualizando: Datos predeterminados de muestra.")
else:
    st.sidebar.error("❌ No se encontraron datos. Por favor, sube un archivo CSV.")

# Selector de navegación entre páginas
pagina = st.sidebar.radio("Navegación", ["Página 1: Visual y Descriptivo", "Página 2: Análisis Poblacional"])

# ==========================================
# PÁGINA 1: MÓDULO VISUAL Y DESCRIPTIVO
# ==========================================
if pagina == "Página 1: Visual y Descriptivo":
    st.title("📊 Análisis Muestral Semanal")
    st.write("Vista gerencial de los datos recolectados en la muestra actual.")
    
    if df is not None:
        # --- A) Módulo Cualitativo ---
        st.header("1. Análisis Cualitativo: Sucursal vs. Satisfacción")
        tabla_obs = pd.crosstab(df['Sucursal'], df['Nivel_Satisfaccion'], margins=True, margins_name="Total")
        
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.subheader("Frecuencias Observadas")
            st.dataframe(tabla_obs)
            
            alfa_p1 = st.slider("Nivel de Significancia (Alfa)", 0.01, 0.10, 0.05, 0.01, key="alfa_p1")
            
            tabla_sin_totales = pd.crosstab(df['Sucursal'], df['Nivel_Satisfaccion'])
            chi2, p_valor, gl, esperadas = chi2_contingency(tabla_sin_totales)
            
            st.metric("Estadístico Chi-Cuadrado de la muestra", round(chi2, 3))
            st.metric("P-Valor", f"{p_valor:.4f}")
            
            if p_valor < alfa_p1:
                st.info(f"💡 **Dinámico:** El p-valor ({p_valor:.4f}) es **menor** que el Alfa seleccionado ({alfa_p1}).")
            else:
                st.warning(f"💡 **Dinámico:** El p-valor ({p_valor:.4f}) es **mayor o igual** que el Alfa seleccionado ({alfa_p1}).")
            
        with col2:
            st.subheader("Distribución de Satisfacción por Sucursal")
            fig_barras = px.histogram(df, x="Sucursal", color="Nivel_Satisfaccion", 
                                      barnorm='percent', text_auto='.1f',
                                      title="Proporción de Satisfacción (%)")
            st.plotly_chart(fig_barras, use_container_width=True)

        st.markdown("---")

        # --- B) Módulo Cuantitativo ---
        st.header("2. Análisis Cuantitativo: Impacto de la Publicidad")
        col3, col4 = st.columns([2, 1])
        
        with col3:
            st.subheader("Dispersión y Tendencia Muestral")
            fig_scatter = px.scatter(df, x="Gasto_Publicidad_Mil_ARS", y="Volumen_Ventas_Unidades", 
                                     trendline="ols", trendline_color_override="red",
                                     title="Gasto en Publicidad vs Ventas",
                                     labels={"Gasto_Publicidad_Mil_ARS": "Publicidad (Miles ARS)", 
                                             "Volumen_Ventas_Unidades": "Ventas (Unidades)"})
            st.plotly_chart(fig_scatter, use_container_width=True)
            
        with col4:
            st.subheader("Indicadores Clave (KPIs)")
            r, _ = pearsonr(df["Gasto_Publicidad_Mil_ARS"], df["Volumen_Ventas_Unidades"])
            r2 = r**2
            
            st.metric("Coeficiente de Correlación (r)", round(r, 3))
            st.metric("Coeficiente de Determinación (R²)", f"{round(r2 * 100, 1)}%")
            
            fuerza = "fuerte" if abs(r) > 0.7 else "moderada" if abs(r) > 0.4 else "débil"
            direccion = "positiva" if r > 0 else "negativa"
            
            st.info(f"**Interpretación de la muestra:** Existe una relación lineal {direccion} y {fuerza}. "
                    f"El {round(r2 * 100, 1)}% de la variación en las ventas se explica por la publicidad.")

    else:
        st.warning("⚠️ Error crítico: No se encontró ninguna base de datos para cargar.")

# ==========================================
# PÁGINA 2: MÓDULO INFERENCIAL Y TÉCNICO
# ==========================================
elif pagina == "Página 2: Análisis Poblacional":
    st.title("🔬 Análisis Poblacional e Inferencial")
    st.write("Vista para analistas de datos: Validación de hipótesis, intervalos de confianza y supuestos del modelo.")
    
    if df is not None:
        # --- 2.1 INFERENCIA CUALITATIVA ---
        st.header("2.1 Inferencia Cualitativa: Prueba de Homogeneidad")
        
        col1, col2 = st.columns([1, 1])
        
        tabla_sin_totales = pd.crosstab(df['Sucursal'], df['Nivel_Satisfaccion'])
        chi2, p_valor, gl, esperadas = chi2_contingency(tabla_sin_totales)
        
        with col1:
            st.subheader("Frecuencias Esperadas ($f_e$)")
            df_esperadas = pd.DataFrame(esperadas, index=tabla_sin_totales.index, columns=tabla_sin_totales.columns)
            st.dataframe(df_esperadas.round(2))
            
            alfa_inf = st.slider("Nivel de Significancia ($\alpha$)", 0.01, 0.10, 0.05, 0.01, key="alfa_p2")
            
        with col2:
            st.subheader("Resultados de la Prueba")
            st.metric("Estadístico Chi-Cuadrado ($\chi^2$)", round(chi2, 3))
            st.metric("Grados de Libertad", gl)
            st.metric("P-Valor", f"{p_valor:.4f}")
            
            if p_valor < alfa_inf:
                st.error(f"**Conclusión:** Se rechaza $H_0$ (p < {alfa_inf}). Hay suficiente evidencia estadística para afirmar que el nivel de satisfacción depende de la sucursal.")
            else:
                st.success(f"**Conclusión:** No se rechaza $H_0$ (p >= {alfa_inf}). No hay evidencia suficiente para afirmar diferencias significativas entre sucursales.")
            
            fe_menores_5 = (esperadas < 5).sum()
            total_celdas = esperadas.size
            if fe_menores_5 / total_celdas <= 0.2:
                st.info("✅ Supuestos validados: Menos del 20% de las frecuencias esperadas son menores a 5.")
            else:
                st.warning("⚠️ Cuidado: Más del 20% de las frecuencias esperadas son menores a 5. La prueba pierde robustez.")

        st.markdown("---")

        # --- 2.2 INFERENCIA CUANTITATIVA ---
        st.header("2.2 Inferencia Cuantitativa: Regresión y Predicción")
        
        X = df["Gasto_Publicidad_Mil_ARS"]
        Y = df["Volumen_Ventas_Unidades"]
        X_sm = sm.add_constant(X)
        modelo = sm.OLS(Y, X_sm).fit()
        
        col3, col4 = st.columns([1, 1])
        
        with col3:
            st.subheader("Prueba de Hipótesis para la Pendiente ($\beta_1$)")
            st.write("$H_0: \\beta_1 = 0$ (No hay relación lineal)")
            st.write("$H_1: \\beta_1 \\neq 0$ (Existe relación lineal)")
            
            t_stat = modelo.tvalues["Gasto_Publicidad_Mil_ARS"]
            p_val_t = modelo.pvalues["Gasto_Publicidad_Mil_ARS"]
            
            st.metric("Estadístico t", round(t_stat, 3))
            st.metric("P-Valor", f"{p_val_t:.4e}")
            
            if p_val_t < alfa_inf:
                st.success("✅ **Conclusión:** Se rechaza $H_0$. El gasto en publicidad influye significativamente sobre las ventas a nivel poblacional.")
            else:
                st.error("❌ **Conclusión:** No se rechaza $H_0$. No hay evidencia poblacional de que la publicidad afecte las ventas.")
                
        with col4:
            st.subheader("Intervalos de Confianza")
            nivel_conf = st.slider("Nivel de Confianza (%)", 90, 99, 95, 1, key="conf_p2")
            alpha_ic = 1 - (nivel_conf / 100)
            
            ic = modelo.conf_int(alpha=alpha_ic)
            st.write(f"**Ordenada al origen ($\\beta_0$):** [{round(ic.loc['const', 0], 2)} ; {round(ic.loc['const', 1], 2)}]")
            st.write(f"**Pendiente ($\\beta_1$):** [{round(ic.loc['Gasto_Publicidad_Mil_ARS', 0], 2)} ; {round(ic.loc['Gasto_Publicidad_Mil_ARS', 1], 2)}]")
            
        st.subheader("Calculadora de Predicciones")
        val_x = st.number_input("Ingrese un valor para Gasto en Publicidad (Miles ARS):", min_value=0.0, value=100.0, step=10.0)
        
        prediccion = modelo.get_prediction([1, val_x])
        res_pred = prediccion.summary_frame(alpha=alpha_ic)
        
        st.write(f"**Venta Promedio Esperada ($\\hat{{Y}}$):** {round(res_pred['mean'][0], 2)} unidades")
        st.write(f"**Intervalo de Confianza (Media esperada de Y):** [{round(res_pred['mean_ci_lower'][0], 2)} ; {round(res_pred['mean_ci_upper'][0], 2)}]")
        st.write(f"**Intervalo de Predicción (Observación individual de Y):** [{round(res_pred['obs_ci_lower'][0], 2)} ; {round(res_pred['obs_ci_upper'][0], 2)}]")

        st.markdown("---")

        # --- 2.3 VALIDACIÓN DE SUPUESTOS ---
        st.header("2.3 Validación Técnica de Supuestos (Análisis de Residuos)")
        
        col5, col6 = st.columns(2)
        
        with col5:
            st.subheader("Residuos vs. Valores Ajustados")
            fig_resid = px.scatter(x=modelo.fittedvalues, y=modelo.resid, 
                                   labels={'x': 'Valores Ajustados (Predicciones)', 'y': 'Residuos'},
                                   title="Residuos vs Ajustados")
            fig_resid.add_hline(y=0, line_dash="dash", line_color="red")
            st.plotly_chart(fig_resid, use_container_width=True)
            
        with col6:
            st.subheader("Gráfico Q-Q (Normalidad)")
            qq = stats.probplot(modelo.resid, dist="norm")
            fig_qq = px.scatter(x=qq[0][0], y=qq[0][1], 
                                labels={'x': 'Cuantiles Teóricos', 'y': 'Cuantiles de los Residuos'},
                                title="Q-Q Plot de los Residuos")
            fig_qq.add_shape(type="line", line=dict(dash="dash", color="red"),
                             x0=min(qq[0][0]), y0=min(qq[0][0]), 
                             x1=max(qq[0][0]), y1=max(qq[0][0]))
            st.plotly_chart(fig_qq, use_container_width=True)

    else:
        st.warning("⚠️ Error crítico: No se encontró ninguna base de datos para cargar.")