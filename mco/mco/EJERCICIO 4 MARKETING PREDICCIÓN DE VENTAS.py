import wooldridge as wd
import statsmodels.api as sm
import pandas as pd

# --------------------------------------------------------------------------------
# CONTEXTO DEL DATASET: 'rdchem'
# --------------------------------------------------------------------------------
# Este conjunto de datos contiene información sobre empresas de la industria química.
# Se utiliza para analizar la relación entre la inversión en Investigación y
# Desarrollo (I+D) y las ventas de una empresa.
#
# VARIABLES QUE UTILIZAREMOS:
# - sales: Ventas anuales de la empresa (en millones de dólares).
# - rd: Gasto anual en I+D de la empresa (en millones de dólares).
#
# OBJETIVO:
# Modelar cómo la inversión en I+D (un tipo de inversión estratégica como el
# marketing) impacta en las ventas.
# --------------------------------------------------------------------------------

# Cargamos el conjunto de datos
df = wd.data('rdchem')

print("=== MODELO MARKETING - PREDICCIÓN DE VENTAS (CON DATOS REALES) ===")
print("Analizando la relación entre Inversión en I+D y Ventas.")

wd.data('rdchem', description=True)

# Modelo MCO: sales = β₀ + β₁*rd + ε
# Variable dependiente (lo que queremos predecir)
y = df['sales']
# Variable independiente (lo que usamos para predecir)
X = df[['rd']]
# Añadimos la constante (β₀ o intercepto) al modelo
X = sm.add_constant(X)

# Creamos y ajustamos el modelo de regresión lineal
modelo_mkt = sm.OLS(y, X).fit()

# Mostramos el resumen del modelo
print(modelo_mkt.summary())

# --- INTERPRETACIÓN DE LOS RESULTADOS ---
print("\\n--- INTERPRETACIÓN DEL MODELO ---")
coef_rd = modelo_mkt.params['rd']
constante = modelo_mkt.params['const']
r_cuadrado = modelo_mkt.rsquared

print(f"1. Coeficiente de 'rd' (β₁): {coef_rd:.2f}")
print(f"   Esto significa que por cada millón de dólares adicional invertido en I+D, se espera que las ventas anuales aumenten en aproximadamente ${coef_rd:.2f} millones, manteniendo todo lo demás constante.")

print(f"\\n2. Constante (β₀): {constante:.2f}")
print(f"   Si una empresa no invirtiera nada en I+D (rd=0), su venta base estimada sería de ${constante:.2f} millones.")

print(f"\\n3. R-cuadrado (R²): {r_cuadrado:.3f}")
print(f"   El {r_cuadrado*100:.1f}% de la variabilidad en las ventas puede ser explicada por la inversión en I+D, según este modelo.")

# --- PREDICCIÓN ---
print("\\n--- PREDICCIÓN CON EL NUEVO MODELO ---")
inversion_nueva = 50 # Ejemplo: una inversión de 50 millones en I+D
ventas_predichas = modelo_mkt.predict([1, inversion_nueva])
print(f"Para una inversión de ${inversion_nueva} millones en I+D, las ventas predichas son de ${ventas_predichas[0]:.2f} millones.")
