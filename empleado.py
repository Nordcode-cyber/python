import os 
import pandas as pd
import matplotlib.pyplot as plt

def clear_console():
  if os.name == "nt":  # Para Windows
    os.system("cls")
clear_console()


datos = pd.read_csv("empleados.csv")

ventas_promedio = datos["ventas"].mean()
ventas_alta = datos["ventas"].max()
ventas_bajo = datos["ventas"].min()
facturacion_promedio = datos["facturacion"].mean()
mejor_facturacion = datos[datos["facturacion"] >=100000]
peor_facturacion = datos[datos["facturacion"] <= 50000]
mantenimiento_bajo = datos[datos["mantenimiento"] <= 73]
mantenimiento_alto = datos[datos["mantenimiento"] > 73]
average_by_ventas = datos.groupby("apellido")["mantenimiento"].mean()
average_by_ventas.plot(kind="bar")

def display_bar_mant(datos):
   plt.xlabel("Apellido")
   plt.ylabel("porcentaje % Mantimiento")
   plt.title("Eficiencia mantenimiento")
   plt.show()
def display_console_ventas(datos):
    print(datos)
    #print(datos.head(5))
    #print(datos.shape)
    #print(datos.columns)
    #print(datos.info)
    print(f"Ventas promedio: {ventas_promedio:.2f}")
    print(f"Venta mas alta: {ventas_alta}")
    print(f"Ventas minimas: {ventas_bajo}")
    print("empleados con mejor mantenimiento")
    print(mantenimiento_alto)
    print("empleados con peor mantenimiento")
    print(mantenimiento_bajo)
    print("empleados con mejor facturacion")
    print(mejor_facturacion)
    print("empleados con peor facturacion")
    print(peor_facturacion)
display_console_ventas(datos)
display_bar_mant(datos)
def display_dispersion_fact(datos):
   plt.scatter(datos["apellido"], datos["facturacion"])
   plt.xlabel("Facturacion")
   plt.ylabel("Miles de pesos")
   plt.title("Facturacion por empleado")
   plt.show()
display_dispersion_fact(datos)
def display_dispersion_quejas(datos):
   plt.scatter(datos["apellido"], datos["quejas"])
   plt.xlabel("empleados")
   plt.ylabel("quejas")
   plt.title("Quejas por empleado")
   plt.show()
display_dispersion_quejas(datos) 

