import wooldridge as wd
import statsmodels.api as sm
import pandas as pd

# --------------------------------------------------------------------------------
# CONTEXTO DEL DATASET: 'hprice1'
# --------------------------------------------------------------------------------
# Este conjunto de datos contiene información sobre precios de viviendas.
# Lo usaremos como una analogía para un sistema IoT: imaginemos que tenemos
# "sensores" en una casa (número de habitaciones, pies cuadrados) y queremos
# predecir una variable de interés (el precio de la casa, análogo al consumo).
#
# VARIABLES QUE UTILIZAREMOS:
# - price: Precio de la vivienda (en miles de dólares).
# - sqrft: Pies cuadrados de la vivienda.
# - bdrms: Número de dormitorios en la vivienda.
#
# OBJETIVO:
# Predecir el precio de una casa basándonos en sus características físicas,
# simulando cómo un sistema IoT predeciría un valor a partir de lecturas de sensores.
# --------------------------------------------------------------------------------

# Cargamos el conjunto de datos
df = wd.data('hprice1')

print("=== MODELO IoT - PREDICCIÓN DE PRECIO DE VIVIENDA (ANALOGÍA) ===")
print("Analizando cómo las características de una casa (sensores) afectan su precio (consumo).")

# Modelo MCO: price = β₀ + β₁*sqrft + β₂*bdrms + ε
# Variable dependiente (lo que queremos predecir)
y = df['price']
# Variables independientes (lecturas de nuestros "sensores")
X = df[['sqrft', 'bdrms']]
# Añadimos la constante (β₀ o intercepto)
X = sm.add_constant(X)

# Creamos y ajustamos el modelo
modelo_iot = sm.OLS(y, X).fit()

# Mostramos el resumen del modelo
print(modelo_iot.summary())

# --- INTERPRETACIÓN DE LOS RESULTADOS ---
print("\\n--- INTERPRETACIÓN DEL MODELO (ANALOGÍA IoT) ---")
coef_sqrft = modelo_iot.params['sqrft']
coef_bdrms = modelo_iot.params['bdrms']
r_cuadrado = modelo_iot.rsquared

print(f"1. Coeficiente de 'sqrft' (Sensor de Superficie): {coef_sqrft:.3f}")
print(f"   Por cada pie cuadrado adicional en la vivienda, se espera que el precio aumente en ${coef_sqrft*1000:.2f}, manteniendo constante el número de dormitorios.")

print(f"\\n2. Coeficiente de 'bdrms' (Sensor de Habitaciones): {coef_bdrms:.3f}")
print(f"   Por cada dormitorio adicional, se espera que el precio aumente en ${coef_bdrms*1000:.2f}, manteniendo constantes los pies cuadrados.")

print(f"\\n3. R-cuadrado (R²): {r_cuadrado:.3f}")
print(f"   El {r_cuadrado*100:.1f}% de la variabilidad en el precio de las viviendas puede ser explicada por los pies cuadrados y el número de dormitorios.")

# --- PREDICCIÓN (SIMULACIÓN DE ALERTA) ---
print("\\n--- PREDICCIÓN CON EL NUEVO MODELO ---")
# Condiciones de una casa específica (lectura de sensores)
pies_cuadrados = 2000
num_habitaciones = 3
condiciones = [1, pies_cuadrados, num_habitaciones] # [const, sqrft, bdrms]
precio_predicho = modelo_iot.predict(condiciones)

print(f"Para una casa con {pies_cuadrados} pies cuadrados y {num_habitaciones} dormitorios:")
print(f"El precio predicho es de ${precio_predicho[0]:.2f} miles de dólares (o ${precio_predicho[0]*1000:,.2f}).")
