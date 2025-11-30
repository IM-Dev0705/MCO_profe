# Ejercicios de MCO - Curso Big Data 40h

> Ejercicios prácticos de Mínimos Cuadrados Ordinarios (MCO) y Data Science aplicados a casos reales

## Descripción

Repositorio con ejercicios y retos del curso de Introducción al Big Data y Data Science (40 horas). Incluye análisis estadísticos, modelos de regresión, predicciones y aplicaciones prácticas de Machine Learning con Python.

## Contenido del Curso

### Ejercicios

1. **Estadística Descriptiva Básica** - Análisis exploratorio de datos y visualizaciones
2. **Teorema del Límite Central** - Demostraciones prácticas y simulaciones
3. **Primer Modelo MCO** - Análisis del sector informática
4. **Marketing y Predicción de Ventas** - Modelos predictivos para ventas
5. **IoT: Predicción de Consumo Energético** - Análisis de series temporales y sensores

### Retos

1. **Análisis de Equidad Salarial** - Detección de brechas salariales usando regresión
2. **Optimización de Marketing** - Análisis ROI y estrategias de inversión
3. **Alertas Tempranas IoT** - Sistemas de detección predictiva de anomalías

## Requisitos Previos

- Python 3.8 o superior
- Conocimientos básicos de estadística
- Familiaridad con análisis de datos

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/NacheTyson/ejercicio1.git
cd ejercicio1
```

### 2. Crear entorno virtual

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar dependencias

#### Opción A: Usando requirements.txt (Recomendado)

```bash
pip install -r requirements.txt
```

#### Opción B: Usando el script de instalación

```bash
cd mco/mco
python install_dependencies.py
```

## Uso

### Menú Interactivo

El proyecto incluye un menú interactivo para ejecutar todos los ejercicios:

```bash
cd mco/mco
python intro.py
```

Esto mostrará un menú donde puedes seleccionar el ejercicio o reto que deseas ejecutar.

### Ejecutar ejercicios individuales

También puedes ejecutar cualquier ejercicio directamente:

```bash
cd mco/mco
python "EJERCICIO 1 ESTADÍSTICA DESCRIPTIVA BÁSICA.py"
python "RETO 1 ANÁLISIS DE EQUIDAD SALARIAL.py"
```

## Tecnologías y Librerías

- **Python 3.x** - Lenguaje principal
- **pandas** - Manipulación y análisis de datos
- **NumPy** - Cálculos numéricos
- **Matplotlib & Seaborn** - Visualización de datos
- **scikit-learn** - Machine Learning
- **statsmodels** - Modelos estadísticos y MCO
- **wooldridge** - Datasets económicos para análisis

## Estructura del Proyecto

```
ejercicio1/
├── mco/
│   └── mco/
│       ├── intro.py                                    # Menú principal
│       ├── install_dependencies.py                      # Instalador de dependencias
│       ├── EJERCICIO 1 ESTADÍSTICA DESCRIPTIVA BÁSICA.py
│       ├── EJERCICIO 2 TEOREMA DEL LÍMITE CENTRAL.py
│       ├── EJERCICIO 5 IOT PREDICCIÓN DE CONSUMO ENERGÉTICO.py
│       ├── RETO 1 ANÁLISIS DE EQUIDAD SALARIAL.py
│       ├── RETO 2 OPTIMIZACIÓN DE MARKETING.py
│       └── RETO 3 ALERTAS TEMPRANAS IOT.py
├── requirements.txt                                     # Dependencias del proyecto
├── .gitignore                                          # Archivos ignorados por git
└── README.md                                           # Este archivo
```

## Datos

Los ejercicios utilizan principalmente datasets de la librería **wooldridge**, que se descarga automáticamente con las dependencias. No necesitas archivos CSV adicionales a menos que un ejercicio específico lo requiera.

## Conceptos Clave Cubiertos

- Estadística descriptiva e inferencial
- Regresión lineal simple y múltiple
- Mínimos Cuadrados Ordinarios (MCO/OLS)
- Análisis de significancia estadística
- Predicción y validación de modelos
- Visualización de datos
- Machine Learning supervisado
- Análisis de series temporales
- Detección de anomalías

## Contribuciones

Este es un proyecto educativo. Si encuentras errores o tienes sugerencias:

1. Abre un **Issue** describiendo el problema o mejora
2. Fork el proyecto y crea un **Pull Request** con tus cambios

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## Autor

**Juan Gutierrez** - [@NacheTyson](https://github.com/NacheTyson)

---

**¿Tienes preguntas?** Abre un issue o contacta al autor.

**¿Te ha sido útil?** Dale una estrella al repositorio.
