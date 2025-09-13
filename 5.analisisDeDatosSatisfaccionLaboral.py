import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

####------------------------------ DEPURACIÓN DE JobSatisfaction ----------------------------

# Cargamos base de datos a depurar 
baseDatos = pd.read_csv('4.baseDeDatosAniosDepurada.csv')

# Se calcula la moda
modaSatisfaccion = baseDatos['JobSatisfaction'].mode()[0]

# Se muestran estadísticas básicas
cantidadDatos = baseDatos['JobSatisfaction'].count()
print("La cantidad de datos analizados fue: ", cantidadDatos)
print("La moda de la satisfacción en el trabajo es: ", modaSatisfaccion)

# Gráfico de caja y bigotes
plt.figure(figsize=(8, 6))
sns.boxplot(x=baseDatos['JobSatisfaction'])
plt.title('Gráfico de caja de la columna JobSatisfaction')
plt.xlabel('JobSatisfaction')
plt.grid(True)
plt.show()

# Reemplazar valores nulos con la moda (código corregido)
baseDatos['JobSatisfaction'] = baseDatos['JobSatisfaction'].fillna(modaSatisfaccion)

# Convertir a enteros (por si acaso)
baseDatos['JobSatisfaction'] = baseDatos['JobSatisfaction'].astype(int)

# Guardar nuevo archivo con la base de datos depurada
baseDatos.to_csv('5.baseDeDatosSatisfaccionDepurada.csv', index=False)