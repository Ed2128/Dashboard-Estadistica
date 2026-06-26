import pandas as pd
import numpy as np

# Fijamos una semilla para que los datos aleatorios sean reproducibles
np.random.seed(42)

# 1. Definir cantidad de casos (60 semanas en total)
n = 60
sucursales = ['Rosario'] * 30 + ['Córdoba'] * 30

# 2. Generar Gasto en Publicidad (Variable X) en miles de pesos
# Rango aleatorio entre 50k y 200k pesos semanales
gasto_publicidad = np.random.uniform(50, 200, n).round(1)

# 3. Generar Volumen de Ventas (Variable Y)
# Creamos una relación lineal intencional para la regresión: Y = 25 + 1.8 * X + Ruido
ruido = np.random.normal(0, 30, n) # Agregamos dispersión realista
volumen_ventas = (25 + 1.8 * gasto_publicidad + ruido).astype(int)

# 4. Generar Nivel de Satisfacción (Cualitativa para Chi-Cuadrado)
# Intencionalmente le daremos a Córdoba un perfil de mayor satisfacción que a Rosario
# para que la prueba de homogeneidad rechace H0 en la Página 2.
satisfaccion = []
for sucursal in sucursales:
    if sucursal == 'Córdoba':
        satisfaccion.append(np.random.choice(['Bajo', 'Medio', 'Alto'], p=[0.1, 0.3, 0.6]))
    else:
        satisfaccion.append(np.random.choice(['Bajo', 'Medio', 'Alto'], p=[0.4, 0.4, 0.2]))

# 5. Armar el DataFrame (Nuestra matriz de datos)
df = pd.DataFrame({
    'Semana_ID': range(1, 61),
    'Sucursal': sucursales,
    'Nivel_Satisfaccion': satisfaccion,
    'Gasto_Publicidad_Mil_ARS': gasto_publicidad,
    'Volumen_Ventas_Unidades': volumen_ventas
})

# 6. Exportar a CSV
df.to_csv('datos_monopatines.csv', index=False, encoding='utf-8')
print("¡Archivo 'datos_monopatines.csv' generado con éxito con 60 registros!")