import pandas as pd

# 1. Cargamos las tablas que suelen tener nulos (Ajusta las rutas)
df_products = pd.read_csv('./data_raw/olist_products_dataset.csv')
df_reviews = pd.read_csv('./data_raw/olist_order_reviews_dataset.csv')

print("--- Diagnóstico Inicial ---")
print(f"Nulos en Productos:\n{df_products.isnull().sum()}\n")

# 2. LIMPIEZA DE PRODUCTOS (Ajustada)
# Rellenamos categorías faltantes
df_products['product_category_name'] = df_products['product_category_name'].fillna('others')

# Rellenamos TODAS las columnas numéricas y de texto restantes con un solo comando
# Esto asegura que el contador llegue a 0
df_products = df_products.fillna({
    'product_name_lenght': 0,
    'product_description_lenght': 0,
    'product_photos_qty': 0,
    'product_weight_g': 0,
    'product_length_cm': 0,
    'product_height_cm': 0,
    'product_width_cm': 0
})

print(f"--- Diagnóstico Final Productos ---")
print(df_products.isnull().sum())


# 3. LIMPIEZA DE REVIEWS
# Las reseñas a veces no tienen título o mensaje (solo estrellas). Rellenamos con 'Sin comentario'
df_reviews['review_comment_title'] = df_reviews['review_comment_title'].fillna('No title')
df_reviews['review_comment_message'] = df_reviews['review_comment_message'].fillna('No message')

print("--- Diagnóstico Post-Limpieza ---")
print(f"Nulos en Productos tras limpiar: {df_products.isnull().sum().sum()}")
print(f"Nulos en Reviews tras limpiar: {df_reviews.isnull().sum().sum()}")

# 4. Guardar los datos limpios (Opcional por ahora)
# df_products.to_csv('./data_raw/olist_products_dataset.csv', index=False)
