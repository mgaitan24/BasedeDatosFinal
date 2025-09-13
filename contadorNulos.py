import pandas as pd

# Cargar el archivo resultante para verificar
df_verificacion = pd.read_csv('6.baseDeDatosFinal.csv')

# Contar los valores nulos en cada columna
nulos_por_columna = df_verificacion.isnull().sum()

print("Valores nulos por columna en la base de datos final:")
print(nulos_por_columna)