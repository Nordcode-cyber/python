import matplotlib.pyplot as plt

# 1. Definir los datos
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

# 2. Crear el gráfico de líneas
plt.plot(x, y)

# 3. Añadir título y etiquetas
plt.title("Mi primer gráfico con Matplotlib")
plt.xlabel("Eje X")
plt.ylabel("Eje Y")

# 4. Mostrar el gráfico
plt.show()
