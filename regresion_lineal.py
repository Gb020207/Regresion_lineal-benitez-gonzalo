
import pandas as pd 
import numpy as np 
import matplotlib.pyplot as mat 

df_tiempo  = [8,14,22,27,33,50,60] 
df_altura = [17,15,14,12,11,6,4]

print("La variable dependiente sera la altura y la variable independiente seria el Tiempo")

df = pd.DataFrame({
    "Tiempo":df_tiempo,
    "Altura":df_altura
})

filas = len(df)

df["x*y"] = df["Tiempo"] * df["Altura"]
df["x^2"] = df["Tiempo"] ** 2
df["y^2"] = df["Altura"] ** 2



print(df)

sumatoria_de_X = df["Tiempo"].sum()
sumatoria_de_Y = df["Altura"].sum()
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
x = np.array(df_tiempo)
y = a + b * x

mat.scatter(df_tiempo,df_altura)
mat.plot(x,y)

mat.title("Regresion lineal")
mat.xlabel("Tiempo")
mat.ylabel("Altura")

mat.show()