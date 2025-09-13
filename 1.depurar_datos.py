import pandas as pd
import numpy as np 

# Cargamos la base de datos desde el archivo CSV
archivoCargado = pd.read_csv('WA_Fn-UseC_-HR-Employee-Attrition (1).csv')

# Obtenemos una lista de todas las columnas excepto 'Attrition'
columnas_a_danar = [col for col in archivoCargado.columns if col != 'Attrition']

# Calculamos el número de filas a eliminar (20% del total)
numero_filas_a_eliminar = int(len(archivoCargado) * 0.20)

# Obtenemos los índices de las filas a eliminar. 
# Usaremos los mismos índices para todas las columnas para mantener la consistencia de los datos.
indices_a_eliminar = archivoCargado.sample(n=numero_filas_a_eliminar, random_state=42).index

# Iteramos a través de las columnas a 'dañar' y establecemos los valores en NaN
for columna in columnas_a_danar:
    archivoCargado.loc[indices_a_eliminar, columna] = np.nan

# Guardamos la base de datos 'dañada' en un nuevo archivo CSV
archivoCargado.to_csv('1.baseDeDatosDaniada.csv', index=False)

print("Valores faltantes por columna después de 'dañar' la base de datos:")
print(archivoCargado.isnull().sum())