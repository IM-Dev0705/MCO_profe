import wooldridge as wd
import statsmodels.api as sm
import pandas as pd

# --------------------------------------------------------------------------------
# CONTEXTO DEL RETO:
# --------------------------------------------------------------------------------
# Utilizando el modelo del Ejercicio 5 (basado en 'hprice1'), este reto
# consiste en crear un sistema de "alerta" o clasificación de precios.
# En lugar de un umbral de consumo, definiremos umbrales de precios para
# clasificar una vivienda como "económica", "estándar" o "premium".
#
# OBJETIVO:
# 1. Definir umbrales de precios.
# 2. Crear una función que clasifique una vivienda según su precio predicho.
# 3. Probar la función con diferentes características de vivienda (lecturas de "sensores").
# --------------------------------------------------------------------------------

# Cargamos el dataset y recreamos el modelo del Ejercicio 5
df = wd.data('hprice1')
y = df['price']
X = sm.add_constant(df[['sqrft', 'bdrms']])
modelo_iot = sm.OLS(y, X).fit()

print("=== RETO 3: SISTEMA DE CLASIFICACIÓN DE VIVIENDAS (ANALOGÍA IoT) ===")
print("Modelo base (price ~ sqrft + bdrms):")
print(modelo_iot.summary())

# 1. Definir umbrales de clasificación de precios (en miles de dólares)
UMBRAL_ECONOMICO = 250
UMBRAL_PREMIUM = 400

# 2. Función de clasificación automática
def clasificar_vivienda(sqrft, bdrms, modelo):
    """
    Clasifica una vivienda en una categoría de precio según su predicción.
    
    Args:
        sqrft (float): Pies cuadrados de la vivienda.
        bdrms (int): Número de dormitorios.
        modelo: El modelo de regresión entrenado.
        
    Returns:
        str: Un mensaje con la clasificación y el precio predicho.
    """
    # Predecir el precio para las características dadas
    condiciones = [1, sqrft, bdrms]
    precio_predicho = modelo.predict(condiciones)[0]
    
    categoria = ""
    if precio_predicho < UMBRAL_ECONOMICO:
        categoria = "🏡 Económica"
    elif precio_predicho >= UMBRAL_PREMIUM:
        categoria = "💎 Premium"
    else:
        categoria = "STANDARD"
        
    return (f"Vivienda de {sqrft} pies² y {bdrms} dorm. -> Precio Predicho: ${precio_predicho*1000:,.2f} -> Clasificación: {categoria}")

# 3. Probar la función con diferentes "lecturas de sensores"
print("\\n--- SIMULACIÓN DE CLASIFICACIÓN DE VIVIENDAS ---")

# Caso 1: Vivienda pequeña
print(clasificar_vivienda(1200, 2, modelo_iot))

# Caso 2: Vivienda mediana
print(clasificar_vivienda(2000, 3, modelo_iot))

# Caso 3: Vivienda grande
print(clasificar_vivienda(2800, 4, modelo_iot))

# Caso 4: Vivienda muy grande (mansión)
print(clasificar_vivienda(4500, 5, modelo_iot))

print("\\nConclusión del Reto:")
print("Hemos creado un sistema que, a partir de 'lecturas de sensores' (características de la casa), puede clasificar automáticamente un activo (la vivienda) en una categoría de valor. Este es un ejemplo práctico de cómo los modelos predictivos se usan para la toma de decisiones automatizada.")
