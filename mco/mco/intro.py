# -*- coding: utf-8 -*-
"""
Menú principal para ejecutar los ejercicios y retos del curso de Big Data.

Instrucciones:
1. Asegúrate de haber instalado las dependencias. Si no lo has hecho, ejecuta primero:
   python install_dependencies.py
2. Ejecuta este script:
   python intro.py
3. Selecciona el número del ejercicio o reto que quieres ejecutar.
"""

import subprocess
import sys
import os

# --- Verificación de dependencias ---
# (Una forma simple de verificar si las librerías principales están)
try:
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    import statsmodels.api as sm
    import wooldridge as wd
    import sklearn
    import seaborn
    print("✅ Librerías base cargadas correctamente.")
    print("-------------------------------------------")
except ImportError as e:
    print(f"❌ Falta una librería esencial: {e.name}")
    print("✋ Por favor, ejecuta primero el script de instalación:")
    print("   python install_dependencies.py")
    sys.exit(1)


def run_script(script_name):
    """Ejecuta un script de Python y espera a que termine."""
    try:
        print(f"\n🚀 Ejecutando: {script_name}...\n")
        # Usamos sys.executable para asegurar que se usa el mismo intérprete de Python
        subprocess.run([sys.executable, script_name], check=True)
        print(f"\n✅ Ejecución de {script_name} finalizada.")
    except FileNotFoundError:
        print(f"❌ Error: El archivo '{script_name}' no se encontró.")
    except subprocess.CalledProcessError:
        print(f"❌ Error durante la ejecución de '{script_name}'. Revisa el script por posibles errores.")
    except Exception as e:
        print(f"❌ Ocurrió un error inesperado: {e}")


def main_menu():
    """Muestra el menú principal y gestiona la selección del usuario."""
    # Diccionario con los scripts disponibles
    scripts = {
        '1': 'EJERCICIO 1 ESTADÍSTICA DESCRIPTIVA BÁSICA.py',
        '2': 'EJERCICIO 2 TEOREMA DEL LÍMITE CENTRAL.py',
        '3': 'EJERCICIO 3 PRIMER MODELO MCO - SECTOR INFORMÁTICA.py',
        '4': 'EJERCICIO 4 MARKETING PREDICCIÓN DE VENTAS.py',
        '5': 'EJERCICIO 5 IOT PREDICCIÓN DE CONSUMO ENERGÉTICO.py',
        '6': 'RETO 1 ANÁLISIS DE EQUIDAD SALARIAL.py',
        '7': 'RETO 2 OPTIMIZACIÓN DE MARKETING.py',
        '8': 'RETO 3 ALERTAS TEMPRANAS IOT.py'
    }

    while True:
        print("\n===== MENÚ PRINCIPAL DEL CURSO =====")
        print("Por favor, selecciona el script que deseas ejecutar:")
        for key, value in scripts.items():
            # Limpiamos el nombre para mostrarlo más amigable
            display_name = os.path.splitext(value)[0].replace('_', ' ').capitalize()
            print(f"  {key}. {display_name}")
        
        print("\n  0. Salir")
        print("====================================")

        choice = input("👉 Ingresa tu opción (0-8): ")

        if choice == '0':
            print("👋 ¡Hasta pronto!")
            break
        
        script_to_run = scripts.get(choice)
        
        if script_to_run:
            if os.path.exists(script_to_run):
                run_script(script_to_run)
            else:
                print(f"❌ Error: El archivo '{script_to_run}' no existe en el directorio actual.")
            input("\n-- Presiona Enter para volver al menú --")
        else:
            print("❌ Opción no válida. Por favor, intenta de nuevo.")

if __name__ == "__main__":
    print("¡Bienvenido al curso de Introducción al Big Data y Data Science!")
    print("Este es el menú principal desde donde podrás ejecutar todos los ejercicios.")
    
    # Aclaración sobre los datos
    print("\nNOTA SOBRE LOS DATOS:")
    print("La mayoría de los ejercicios cargan datasets directamente desde la librería 'wooldridge'.")
    print("No necesitas archivos CSV separados a menos que un ejercicio lo especifique.\n")

    main_menu()
