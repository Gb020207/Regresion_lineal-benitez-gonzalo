
import pandas as pd 
import numpy as np 
import matplotlib.pyplot as mat 

df_cantidad_horas  = [120.2,133.5,548.9,254.6,147.2,178,426.5,450,355.7,756.7,351.3] 
df_notas = [2,4,9,6,1,3,10,8,7,9,8]

print("La variable dependiente sera la cantidad de horas y la variable independiente seria la calificacion")

df = pd.DataFrame({
    "Cantidad_de_horas":df_cantidad_horas,
    "Calificacion":df_notas
})

filas = len(df)

df["x*y"] = df["Cantidad_de_horas"] * df["Calificacion"]
df["x^2"] = df["Cantidad_de_horas"] ** 2
df["y^2"] = df["Calificacion"] ** 2



print(df)

sumatoria_de_X = df["Cantidad_de_horas"].sum()
sumatoria_de_Y = df["Calificacion"].sum()
sumatoria_de_XY = df["x*y"].sum()
sumatoria_de_X2 = df["x^2"].sum()
sumatoria_de_Y2 = df["y^2"].sum()

print("---------Sumatorias--------")
print("Suma de X:",sumatoria_de_X)
print("Suma de Y:",sumatoria_de_Y)
print("Suma de X*Y:",sumatoria_de_XY)
print("Suma de X^2:",sumatoria_de_X2)
print("Suma de Y^2:",sumatoria_de_Y2)

#------Pendiente y Ordenada al origen------

b = ((filas * sumatoria_de_XY) - (sumatoria_de_X*sumatoria_de_Y)) / ((filas * sumatoria_de_X2) - (sumatoria_de_X ** 2))

a = ((sumatoria_de_Y * sumatoria_de_X2) - (sumatoria_de_XY * sumatoria_de_X)) / ((filas * sumatoria_de_X2)- (sumatoria_de_X ** 2))

print("------Recta de regresion------")
print(f"y= {a:.2f} + {b:.2f}x")
r = ((filas * sumatoria_de_XY) - (sumatoria_de_X * sumatoria_de_Y)) / np.sqrt(((filas * sumatoria_de_X2) - (sumatoria_de_X ** 2 )) * ((filas * sumatoria_de_Y2) - (sumatoria_de_Y ** 2)))
print("-----Correlacion-----")
print(f"r = {r:.4f}")

r2 = r ** 2

print(f"r^2 = {r2:.4f}")

if r > 0:
    print("La correlacion es positiva")
elif r < 0:
    print("La correlacion es negativa")
else:
    print("No existe correlacion")


print(f"El modelo explica aproximadamente el {r2 * 100:.2f}% de la variabilidad.")
x = np.array(df_cantidad_horas)
y = a + b * x

mat.scatter(df_cantidad_horas,df_notas)
mat.plot(x,y)

mat.title("Regresion lineal")
mat.xlabel("Cantidad de horas")
mat.ylabel("Calificacion")

mat.show()

