import pandas as pd
import math
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt

####------------------------------ DEPURACIÓN DE LA EDAD ----------------------------
#Cargamos base de datos a depurar 

baseDatos = pd.read_csv('2.baseDeDatosLimpia.csv')

#Se calcula la media de la edad ignorando los datos vacios

mediaEdad = baseDatos['Age'].mean()

# Se calculan otros datos importantes
cantidadDatos = baseDatos['Age'].count()
varianzaEdad = baseDatos['Age'].var()
desviacionEstandar = math.sqrt(varianzaEdad) 

# se muestran los datos

print("La cantidad de datos analizados fue: ", cantidadDatos)
print("la media de la edad es: ",mediaEdad)
print("La varianza de los datos es: ", varianzaEdad)
print("La desviación estandar es: ", desviacionEstandar)


# Se crea grafico de caja y bigotes para analizar mejor la información y ver valores extremos. 

plt.figure(figsize=(8, 6))
sns.boxplot(x=baseDatos['Age'])
plt.title('Gráfico de caja de la columna Edad')
plt.xlabel('Edad')
plt.grid(True)
plt.show()

#Luego de los analisis no se recomienda usar la media para encontrar los datos faltantes
#Esto debido a que hay valores muy dispersos a la media, se recomienda la mediana

#Calculo de la mediana

mediana = baseDatos['Age'].median()
print("La mediana es:", mediana)

# Se logra identificar que si bien hay dispeción en los datos, esta es simetrica, 
# para encontrar los datos faltantes se utilizará la media y la desviación estandar
# Generando datos aleatorios entre 36 y 9 por arriba y 9 por abajo


# Abajo de muestra el codigo para realizar este proceso

valoresVacios = baseDatos['Age'].isnull().sum() # se encuentran los valores nulos de la columna
valoresAleatorios = np.random.normal(mediana,desviacionEstandar,valoresVacios) #genera 294 valores aleatorios

#rellenar valores nulos de la columna age

baseDatos.loc[baseDatos['Age'].isnull(),'Age'] = valoresAleatorios
#Convertir datos a enteros
baseDatos['Age'] = baseDatos['Age'].astype(int)
#Guardar excel nuevo con la base de datos depurada en la columna edad

baseDatos.to_csv('3.baseDeDatosEdadDepurada.csv', index=False)




