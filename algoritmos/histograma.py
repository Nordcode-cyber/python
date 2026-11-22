import matplotlib.pyplot as plt

# Datos de ejemplo
x = [1, 2, 3, 4, 5,6,7,8]
y = [10, 15, 7,6, 5, 2,1,1.2]

# Crear el gráfico
plt.plot(x, y, marker='o')
plt.title('Ejemplo de Gráfico de Líneas')
plt.xlabel('Eje X')
plt.ylabel('Eje Y')
plt.show()
