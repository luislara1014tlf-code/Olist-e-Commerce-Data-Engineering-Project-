import pandas as pd
import os

# 1. Definir la ruta de la carpeta de datos
ruta_raw = './data_raw/'

# 2. Listar todos los archivos CSV en esa carpeta
archivos = [f for f in os.listdir(ruta_raw) if f.endswith('.csv')]

print(f"📂 Se encontraron {len(archivos)} archivos para procesar.\n")

# 3. Diccionario para guardar todos los DataFrames (Tablas)
datasets = {}

# 4. Bucle para leer cada archivo automáticamente
for archivo in archivos:
    nombre_tabla = archivo.replace('.csv', '') # Quitamos el .csv para el nombre
    datasets[nombre_tabla] = pd.read_csv(os.path.join(ruta_raw, archivo))
    
    # Informe rápido de cada tabla
    filas = datasets[nombre_tabla].shape[0]
    nulos = datasets[nombre_tabla].isnull().sum().sum()
    
    print(f"✅ Tabla: {nombre_tabla}")
    print(f"   Registros: {filas} | Nulos totales: {nulos}")
    print("-" * 30)

print("\n🚀 ¡Todas las tablas han sido cargadas en la memoria de Python!")
