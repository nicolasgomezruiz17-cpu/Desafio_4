import pandas as pd

dataFrame = pd.read_csv("src/assets/documents/resumen_resultados_astronautas.csv")

print("-------------------------------------------------------------------------")
print("DATAFRAME")
print("-------------------------------------------------------------------------")

print(dataFrame)

print("-------------------------------------------------------------------------")
print("COLUMNA NUEVA IMC")
print("-------------------------------------------------------------------------")

dataFrame["IMC"] = dataFrame["peso"] / (dataFrame["altura"] / 100) ** 2

print(dataFrame)

print("-------------------------------------------------------------------------")
print("COLUMNA NUEVA PROMEDIO_EVALUACIONES")
print("-------------------------------------------------------------------------")

dataFrame["promedio_evaluaciones"] = dataFrame.iloc[:, 4:7].mean(axis=1)
print(dataFrame)


print("-------------------------------------------------------------------------")
print("DATAFRAME FILTRADO")
print("-------------------------------------------------------------------------")

resumen = dataFrame[(dataFrame["IMC"]>=18.5)&(dataFrame["IMC"]<=24.9)&(dataFrame["promedio_evaluaciones"]>=87)]

print(resumen)

print("-------------------------------------------------------------------------")
print("DATAFRAME MODIFICADO EN LA COLUMNA CALIFICA PARA QUE DIGA SI")
print("-------------------------------------------------------------------------")

resumen["califica"] = "Si"
print(resumen)

print("-------------------------------------------------------------------------")
print("INDICES ORDENADOS")
print("-------------------------------------------------------------------------")


print(resumen.reset_index())


ruta = "src/assets/files/"

resumen.to_csv (ruta + "astronautas_calificados.csv", sep=",")



