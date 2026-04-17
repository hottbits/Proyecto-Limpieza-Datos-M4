import pandas as pd
import os

# Esto le dice a Python que use la carpeta donde está este archivo
ruta_actual = os.path.dirname(os.path.abspath(__file__))
nombre_archivo = os.path.join(ruta_actual, 'datos_crudos.csv')

data = {
    'Producto': ['Laptop', 'Mouse', 'Teclado', 'Laptop', 'Monitor', 'Cámara', None],
    'Precio': [1200, 25, 45, 1200, -500, 150, 300],
    'Fecha': ['2024-01-01', '2024-01-02', '2024-01-02', '2024-01-01', '2024-01-05', None, '2024-01-07']
}

df = pd.DataFrame(data)
df.to_csv(nombre_archivo, index=False)

print(f"✅ ARCHIVO CREADO EN: {nombre_archivo}")