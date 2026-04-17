import pandas as pd
import numpy as np

# 1. Cargamos los datos
df = pd.read_csv('datos_crudos.csv')

# 2. Eliminamos duplicados (Wrangling)
df = df.drop_duplicates()

# 3. Arreglamos valores vacíos (Imputación)
df['Producto'] = df['Producto'].fillna('Desconocido')
df['Fecha'] = df['Fecha'].fillna('2024-01-01')

# 4. Corregimos precios negativos usando NumPy
df['Precio'] = np.abs(df['Precio'])

# 5. Exportamos el resultado (Entregable 2 de tu PDF)
df.to_csv('dataset_final_limpio.csv', index=False)
df.to_excel('dataset_final_limpio.xlsx', index=False)

print("--- DATOS LIMPIOS ---")
print(df)
print("\n✅ Se han generado los archivos CSV y Excel limpios.")