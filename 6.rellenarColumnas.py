import pandas as pd
import numpy as np

# 1. Cargamos la base de datos 'dañada' que contiene todos los valores nulos
baseDatos = pd.read_csv('5.baseDeDatosSatisfaccionDepurada.csv')

# 2. Definimos las columnas que ya fueron rellenadas en tus scripts
columnas_ya_rellenadas = ['Age', 'YearsAtCompany', 'JobSatisfaction']

# 3. Creamos listas de las columnas que quedan por rellenar
columnas_numericas = ['DistanceFromHome', 'DailyRate', 'HourlyRate', 'MonthlyIncome', 
                      'MonthlyRate', 'NumCompaniesWorked', 'PercentSalaryHike', 
                      'RelationshipSatisfaction', 'StockOptionLevel', 'TotalWorkingYears', 
                      'TrainingTimesLastYear', 'WorkLifeBalance', 'YearsInCurrentRole', 
                      'YearsSinceLastPromotion', 'YearsWithCurrManager']

columnas_categoricas = ['BusinessTravel', 'Department', 'EducationField', 'JobRole', 
                        'MaritalStatus', 'OverTime', 'Gender', 'Education', 
                        'EnvironmentSatisfaction', 'JobInvolvement', 'JobLevel', 'PerformanceRating']

# 4. Rellenamos las columnas numéricas con una distribución normal
print("Rellenando columnas numéricas con distribución normal...")
for col in columnas_numericas:
    if baseDatos[col].isnull().sum() > 0:
        mediana = baseDatos[col].median()
        desviacion = baseDatos[col].std()
        
        indices_con_nan = baseDatos[baseDatos[col].isnull()].index
        valores_vacios = len(indices_con_nan)
        
        valores_aleatorios = np.random.normal(mediana, desviacion, valores_vacios)
        
        if col in ['NumCompaniesWorked', 'TotalWorkingYears', 'YearsInCurrentRole', 
                   'YearsSinceLastPromotion', 'YearsWithCurrManager']:
            valores_aleatorios[valores_aleatorios < 0] = 0
            
        baseDatos.loc[indices_con_nan, col] = valores_aleatorios

# 5. Rellenamos las columnas categóricas con la moda
print("Rellenando columnas categóricas con la moda...")
for col in columnas_categoricas:
    if baseDatos[col].isnull().sum() > 0:
        moda = baseDatos[col].mode()[0]
        baseDatos[col] = baseDatos[col].fillna(moda)

# 6. Convertimos a enteros las columnas que lo requieran
print("Convirtiendo columnas a tipo entero...")
columnas_a_int = columnas_numericas + ['Education', 'EnvironmentSatisfaction', 'JobInvolvement', 
                                       'JobLevel', 'RelationshipSatisfaction', 'StockOptionLevel', 
                                       'TrainingTimesLastYear', 'WorkLifeBalance', 'PerformanceRating']

for col in columnas_a_int:
    if baseDatos[col].isnull().sum() == 0:
        baseDatos[col] = baseDatos[col].astype(int)

# 7. Guardar el nuevo DataFrame con todos los valores rellenados
baseDatos.to_csv('6.baseDeDatosFinal.csv', index=False)

print("\nProceso de imputación de las columnas restantes completado.")
print("El archivo 'baseDeDatosFinal.csv' ha sido creado.")
print("Verificación de valores faltantes en las columnas procesadas:")
print(baseDatos[columnas_numericas + columnas_categoricas].isnull().sum())