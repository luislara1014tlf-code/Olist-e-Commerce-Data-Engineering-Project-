import pandas as pd
import os
from sqlalchemy import create_engine
import urllib

# 1. CONEXIÓN (La que ya nos funcionó)
server_name = '.' 
database_name = 'Olist_DB'
params = urllib.parse.quote_plus(f"DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server_name};DATABASE={database_name};Trusted_Connection=yes;")
engine = create_engine(f"mssql+pyodbc:///?odbc_connect={params}", fast_executemany=False)

# 2. RUTA DE TUS ARCHIVOS
ruta_raw = './data_raw/'
archivos = [f for f in os.listdir(ruta_raw) if f.endswith('.csv')]

print(f"📂 Se encontraron {len(archivos)} archivos. Iniciando carga masiva...\n")

# 3. BUCLE DE CARGA AUTOMÁTICA
for archivo in archivos:
    nombre_tabla = archivo.replace('olist_', '').replace('_dataset', '').replace('.csv', '')
    
    try:
        print(f"⏳ Procesando: {nombre_tabla}...")
        df = pd.read_csv(os.path.join(ruta_raw, archivo))
        
        # Limpieza básica rápida para evitar errores de nulos en SQL
        df = df.fillna('Unknown')
        
        # CARGA A SQL
        df.to_sql(nombre_tabla, con=engine, index=False, if_exists='replace', chunksize=100)
        print(f"✅ Tabla '{nombre_tabla}' cargada con éxito.")
        
    except Exception as e:
        print(f"❌ Error en tabla {nombre_tabla}: {e}")

print("\n🚀 ¡MISIÓN CUMPLIDA! Tu Data Warehouse en SQL Server está poblado.")