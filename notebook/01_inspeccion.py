import pandas as pd

# 1. Cargar el dataset
df_customers = pd.read_csv('./data_raw/olist_customers_dataset.csv')

print("✅ Archivo cargado correctamente.\n")

# 2. ¿Cuántas filas y columnas tenemos?
print(f"La tabla tiene {df_customers.shape[0]} filas y {df_customers.shape[1]} columnas.\n")

# 3. ¿Hay datos faltantes (Nulos)?
print("--- Conteo de valores nulos por columna ---")
print(df_customers.isnull().sum())

# 4. ¿Hay filas duplicadas?
duplicados = df_customers.duplicated().sum()
print(f"\nFilas totalmente duplicadas: {duplicados}")
