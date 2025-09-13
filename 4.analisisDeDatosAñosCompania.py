import pandas as pd
import math
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt

####------------------------------ DEPURACIÓN DE LA anios compania ----------------------------
#Cargamos base de datos a depurar 

baseDatos = pd.read_csv('3.baseDeDatosEdadDepurada.csv')

#Se calcula los años promedio ignorando los vacios

mediaAnios = baseDatos['YearsAtCompany'].mean()

# Se calculan otros datos importantes
cantidadDatos = baseDatos['YearsAtCompany'].count()
varianzaAnios = baseDatos['YearsAtCompany'].var()
desviacionEstandar = math.sqrt(varianzaAnios) 

# se muestran los datos

print("La cantidad de datos analizados fue: ", cantidadDatos)
print("Los años promedio es: ", mediaAnios )
print("La varianza de los datos es: ", varianzaAnios)
print("La desviación estandar es: ", desviacionEstandar)


# Se crea grafico de caja y bigotes para analizar mejor la información y ver valores extremos. 

plt.figure(figsize=(8, 6))
sns.boxplot(x=baseDatos['YearsAtCompany'])
plt.title('Gráfico de caja de la columna YearsAtCompany')
plt.xlabel('YearsAtCompany')
plt.grid(True)
plt.show()

#Luego de los analisis no se recomienda usar la media para encontrar los datos faltantes
#Esto debido a que hay valores muy dispersos a la media y valores atipicos, se recomienda la mediana

#Calculo de la mediana

medianaAnios = baseDatos['YearsAtCompany'].median()
print("La mediana es:", medianaAnios)

# Se logra identificar que los datos no son simetricos, la mediana es menor a la media
# esto sugiere que hay datos atipicos que afectan la media. 

# para encontrar los datos faltantes se utilizará la mediana y la desviación estandar


# Abajo de muestra el codigo para realizar este proceso


valoresVacios = baseDatos['YearsAtCompany'].isnull().sum() # se encuentran los valores nulos de la columna
valoresAleatorios = np.random.normal(medianaAnios,desviacionEstandar,valoresVacios) #genera 294 valores aleatorios

#Sin embargo estos valores aleatorios no pueden ser negativos. 
#se debe tener en cuenta porque la mediana es de 5 pero la desviación es de 6 lo que podria generar años negativos


valoresAleatorios[valoresAleatorios<0]=0


#rellenar valores nulos de la columna YearsAtCompany

baseDatos.loc[baseDatos['YearsAtCompany'].isnull(),'YearsAtCompany'] = valoresAleatorios
#Convertir datos a enteros
baseDatos['YearsAtCompany'] = baseDatos['YearsAtCompany'].astype(int)
#Guardar excel nuevo con la base de datos depurada en la columna edad

baseDatos.to_csv('4.baseDeDatosAniosDepurada.csv', index=False)





