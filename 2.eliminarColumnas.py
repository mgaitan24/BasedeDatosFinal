import pandas as pd

# 1. Cargamos la base de datos 'dañada'
archivoCargado = pd.read_csv('1.baseDeDatosDaniada.csv')

# 2. Definimos y eliminamos las columnas innecesarias y de baja relevancia
columnas_a_eliminar = ['EmployeeCount', 'StandardHours', 'EmployeeNumber', 'Over18']

df_limpio = archivoCargado.drop(columns=columnas_a_eliminar, axis=1)

# 3. Guardamos el nuevo DataFrame limpio en un archivo CSV
# 'index=False' evita que se guarde la columna de índices de Pandas
df_limpio.to_csv('2.baseDeDatosLimpia.csv', index=False)

print("¡Base de datos limpia guardada exitosamente como '2.baseDeDatosLimpia.csv'!")

# Guardamos la nueva base de datos en un nuevo archivo CSV
df_verificacion = pd.read_csv('2.baseDeDatosLimpia.csv')
print("\nForma del nuevo archivo guardado:", df_verificacion.shape)
print("Columnas del nuevo archivo guardado:")
print(df_verificacion.columns)