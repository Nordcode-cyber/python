import random
import matplotlib.pyplot as plt
import matplotlib.animation as animation

def bubble_sort_visual(data):
    """Generador que hace el ordenamiento y 'cede' (yield) 
    el estado de la lista en cada intercambio."""
    n = len(data)
    for i in range(n):
        for j in range(0, n - i - 1):
            if data[j] > data[j + 1]:
                # Intercambio
                data[j], data[j + 1] = data[j + 1], data[j]
                # Entregamos una copia de la lista actual para graficarla
                yield data

def update_fig(data, rects):
    """Actualiza la altura de las barras en el gráfico."""
    for rect, val in zip(rects, data):
        rect.set_height(val)

# 1. Configuración inicial de los datos
num_elementos = 100
datos = list(range(1, num_elementos + 1))
random.shuffle(datos) # Desordenamos la lista

# 2. Configuración de la gráfica de Matplotlib
fig, ax = plt.subplots()
ax.set_title("Visualización de Bubble Sort")
# Creamos las barras iniciales
barras = ax.bar(range(len(datos)), datos, align="edge", color="skyblue")

# Fijamos los límites de los ejes para que no se muevan
ax.set_xlim(0, num_elementos)
ax.set_ylim(0, int(num_elementos * 1.1))

# 3. Crear la animación
# Pasamos la función generadora en 'frames'
anim = animation.FuncAnimation(
    fig, 
    func=update_fig, 
    fargs=(barras,), 
    frames=bubble_sort_visual(datos), 
    interval=50, # Velocidad en milisegundos
    repeat=False,
    cache_frame_data=False
)

plt.show()