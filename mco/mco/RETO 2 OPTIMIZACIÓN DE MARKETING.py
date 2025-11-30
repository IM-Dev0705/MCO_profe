import wooldridge as wd
import statsmodels.api as sm
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# --------------------------------------------------------------------------------
# CONTEXTO DEL RETO:
# --------------------------------------------------------------------------------
# Utilizando el modelo del Ejercicio 4 (basado en 'rdchem'), este reto busca
# explorar la relación entre la inversión en I+D y las ventas. A diferencia
# de un modelo con precios, aquí no buscamos "optimizar" un precio, sino
# entender y visualizar el impacto directo de la inversión.
#
# OBJETIVO:
# 1. Visualizar la relación entre inversión en I+D (rd) y ventas (sales).
# 2. Usar el modelo para predecir ventas para diferentes niveles de inversión.
# --------------------------------------------------------------------------------

# Cargamos el dataset y recreamos el modelo del Ejercicio 4
df = wd.data('rdchem')
y = df['sales']
X = sm.add_constant(df[['rd']])
modelo_mkt = sm.OLS(y, X).fit()

print("=== RETO 2: ANÁLISIS DE INVERSIÓN Y VENTAS ===")
print("Modelo base (sales ~ rd):")
print(modelo_mkt.summary())

# 1. Visualización de la relación
print("\\n--- 1. Visualizando la relación I+D vs. Ventas ---")
plt.figure(figsize=(10, 6))
# Gráfico de dispersión con los datos reales
plt.scatter(df['rd'], df['sales'], alpha=0.6, label='Datos Reales (Empresas)')
# Línea de regresión del modelo
rd_range = np.linspace(df['rd'].min(), df['rd'].max(), 100)
sales_pred = modelo_mkt.predict(sm.add_constant(rd_range))
plt.plot(rd_range, sales_pred, color='red', linewidth=2, label='Línea de Regresión del Modelo')

plt.title('Impacto de la Inversión en I+D sobre las Ventas')
plt.xlabel('Inversión en I+D (millones de $)')
plt.ylabel('Ventas (millones de $)')
plt.legend()
plt.grid(True)
print("Mostrando gráfico...")
plt.show()

# 2. Predicción para diferentes niveles de inversión
print("\\n--- 2. Predicciones para diferentes escenarios de inversión ---")
inversiones = [10, 50, 100, 200] # Ejemplos en millones de dólares

for inv in inversiones:
    ventas_estimadas = modelo_mkt.predict([1, inv])[0]
    print(f"   - Para una inversión de ${inv} millones en I+D, las ventas estimadas son de ${ventas_estimadas:.2f} millones.")

print("\\nConclusión del Reto:")
print("El gráfico y las predicciones confirman una fuerte relación lineal positiva: a mayor inversión en I+D, mayores son las ventas esperadas. Esto permite a una empresa estimar el retorno de su inversión en innovación.")
