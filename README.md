# Dashboard Estadístico - TIGRE 2 (Empresa de Monopatines)

Dashboard interactivo desarrollado para el monitoreo de indicadores clave de rendimiento (KPIs) y análisis estadístico inferencial de la empresa de monopatines eléctricos.

## Descripción del Proyecto
Este proyecto forma parte del Trabajo Integrador Grupal Relevante (TIGRE 2) de la asignatura Estadística II (2026). El tablero permite:
* **Página 1**: Visualización descriptiva y muestral para la toma de decisiones gerenciales.
* **Página 2**: Análisis inferencial poblacional, validación de hipótesis, intervalos de confianza y diagnóstico de supuestos estadísticos.

## Requisitos Técnicos
Para ejecutar este proyecto localmente, asegúrate de tener instalado **Python 3.12+**.

### Instalación de dependencias
Ejecuta el siguiente comando en tu terminal para instalar las librerías necesarias:
```bash
pip install -r requirements.txt
```
# Instrucciones de Uso

## 1. Generación de Datos

El proyecto incluye un script para simular el comportamiento de **60 semanas de operación**. Para regenerar o actualizar la base de datos CSV, ejecuta:

```bash
python generador_datos.py
```

Este comando creará o sobrescribirá el archivo **`datos_monopatines.csv`** en el directorio raíz.

---

## 2. Ejecución del Dashboard

Para levantar el servidor local y visualizar el tablero, utiliza el siguiente comando:

```bash
python -m streamlit run app.py
```

Se abrirá automáticamente una pestaña en tu navegador web.

---

## 3. Dinámica de Carga Semanal

El dashboard cuenta con un cargador de archivos en la barra lateral izquierda. Puedes subir cualquier archivo con formato **`.csv`** que respete la siguiente estructura de columnas:

* `Sucursal`
* `Nivel_Satisfaccion`
* `Gasto_Publicidad_Mil_ARS`
* `Volumen_Ventas_Unidades`

---

# Tecnologías Utilizadas

* **Streamlit:** Framework para el desarrollo de la interfaz web.
* **Pandas / NumPy:** Procesamiento y manipulación de datos.
* **Plotly:** Visualización interactiva de gráficos.
* **Scipy / Statsmodels:** Análisis estadístico inferencial y validación de modelos.
