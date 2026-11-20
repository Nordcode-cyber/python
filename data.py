import os 
import pandas as pd
import matplotlib.pyplot as plt

def clear_console():
  if os.name == "nt":  # Para Windows
    os.system("cls")
clear_console()


datos = pd.read_csv("estudiantes.csv")
average_score = datos["puntaje"].mean()
highest_score = datos["puntaje"].max()
lowest_score = datos["puntaje"].min()
high_scores = datos[datos["puntaje"] >= 90]
frequent_studiers = datos[datos["horas_estudio"] > 5]
average_by_grade = datos.groupby("grado")["puntaje"].mean()
average_by_grade.plot(kind="bar")
def display_dispersion(datos):
   plt.xlabel("Grado")
   plt.ylabel("puntuacion promedio")
   plt.title("puntuación promedio por grado")
   plt.show()
display_dispersion(datos)
def display_console(datos):
    print(datos)
    print(datos.head(5))
    print(datos.shape)
    #print(datos.columns)
    #print(datos.info)
    print(f"Puntuacion promedio: {average_score:.2f}")
    print(f"Puntaje mas alto: {highest_score}")
    print(f"Puntaje mas bajo: {lowest_score}")
    print("Las calificaciones mas altas: ")
    print(high_scores)
    print("Alumnos que estudian mas de 5 horas: ")
    print(frequent_studiers)
display_console(datos)
def display_bar(datos):
   plt.scatter(datos["horas_estudio"], datos["puntaje"])
   plt.xlabel("Horas de estudio")
   plt.ylabel("puntuacion examen")
   plt.title("Horas de estudio vs. puntuacion examen")
   plt.show()
display_bar(datos)

   