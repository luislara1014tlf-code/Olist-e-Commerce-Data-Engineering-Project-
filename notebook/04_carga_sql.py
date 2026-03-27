import pandas as pd
from sqlalchemy import create_engine
import urllib

# 1. USA EL PUNTO (.) O EL NOMBRE QUE VIMOS EN SSMS
server_name = '.' 
database_name = 'Olist_DB'

# 2. CONEXIÓN CON DRIVER 17 (La más estable del mercado)
params = urllib.parse.quote_plus(
    f"DRIVER={{ODBC Driver 17 for SQL Server}};"
    f"SERVER={server_name};"
    f"DATABASE={database_name};"
    f"Trusted_Connection=yes;"
)

# El secreto: fast_executemany=False para evitar el error HY104
engine = create_engine(f"mssql+pyodbc:///?odbc_connect={params}", fast_executemany=False)

print(f"⏳ Conectando con Driver 17 a: {server_name}...")

try:
    df = pd.read_csv('./data_raw/olist_customers_dataset.csv')
    print("🚀 Cargando datos (esto puede tardar unos segundos)...")
    
    # Subimos los datos con un tamaño de lote pequeño para mayor seguridad
    df.to_sql('customers', con=engine, index=False, if_exists='replace', chunksize=50)
    
    print("✅ ¡VICTORIA! La tabla 'customers' está en tu SQL Server.")
except Exception as e:
    print(f"❌ ERROR: {e}")
