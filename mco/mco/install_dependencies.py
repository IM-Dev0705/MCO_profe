#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de instalación de dependencias para el curso de Big Data.

Este script lee el archivo `requirements.txt` y utiliza pip para instalar
las librerías necesarias en el entorno de Python actual.
"""

import subprocess
import sys
import os

def install_requirements():
    """
    Instala las dependencias listadas en requirements.txt.
    """
    # La ruta al archivo requirements.txt en el mismo directorio que el script
    requirements_path = os.path.join(os.path.dirname(__file__), 'requirements.txt')

    if not os.path.exists(requirements_path):
        print(f"❌ ERROR: No se encuentra el archivo '{requirements_path}'.")
        print("Asegúrate de que 'requirements.txt' esté en el mismo directorio que este script.")
        return False

    try:
        print("=============================================")
        print("📦 INSTALANDO DEPENDENCIAS DEL CURSO...")
        print(f"🐍 Usando el intérprete: {sys.executable}")
        print("=============================================")
        
        # Comando para instalar usando pip
        # Usamos sys.executable para garantizar que se instale en el entorno correcto
        command = [sys.executable, "-m", "pip", "install", "--upgrade", "-r", requirements_path]
        
        # Ejecutamos el comando y mostramos la salida en tiempo real
        process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8')
        
        while True:
            output = process.stdout.readline()
            if output == '' and process.poll() is not None:
                break
            if output:
                print(output.strip())
        
        # Verificamos si hubo errores
        if process.poll() != 0:
            print("\n❌ HUBO UN ERROR DURANTE LA INSTALACIÓN.")
            print("💡 SOLUCIÓN:")
            print("   1. Asegúrate de tener pip instalado y actualizado (`python -m pip install --upgrade pip`).")
            print(f"   2. Intenta ejecutar manualmente en tu terminal: pip install -r {requirements_path}")
            return False
        
        print("\n✅ ¡DEPENDENCIAS INSTALADAS CORRECTAMENTE!")
        return True

    except Exception as e:
        print(f"❌ OCURRIÓ UN ERROR INESPERADO: {e}")
        print("Por favor, contacta al instructor o revisa tu instalación de Python.")
        return False

if __name__ == "__main__":
    if install_requirements():
        print("\n🎉 ¡Excelente! El entorno está listo.")
        print("Ahora puedes ejecutar el menú principal del curso:")
        print("👉 python intro.py")
    else:
        print("\n😕 No se pudieron instalar las dependencias.")
        print("Por favor, revisa los mensajes de error de arriba y vuelve a intentarlo.")
