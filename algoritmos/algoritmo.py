import matplotlib.pyplot as plt
import numpy as np

# Generar datos para el eje X (tamaño de la entrada 'n')
# Evitamos el 0 porque log(0) no está definido
n = np.linspace(1, 100, 400)

# Calcular los valores de Y para las diferentes complejidades
y_log = np.log2(n)   # O(log n) - Usamos base 2 por ser común en ciencias de la computación
y_linear = n        # O(n) como referencia
y_constant = np.ones_like(n) * 2  # O(1) como referencia

# Configurar el tamaño del gráfico
plt.figure(figsize=(10, 6))

# Dibujar las curvas
plt.plot(n, y_log, label='$O(\\log n)$ (Logarítmica)', color='dodgerblue', linewidth=2.5)
plt.plot(n, y_linear, label='$O(n)$ (Lineal)', color='tomato', linestyle='--', linewidth=1.5)
plt.plot(n, y_constant, label='$O(1)$ (Constante)', color='forestgreen', linestyle=':', linewidth=1.5)

# Añadir títulos y etiquetas de los ejes
plt.title('Visualización de la Complejidad Temporal: $O(\\log n)$', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Tamaño de la entrada ($n$)', fontsize=12)
plt.ylabel('Operaciones / Tiempo estimado', fontsize=12)

# Ajustar límites de los ejes para enfocar la curva logarítmica
plt.xlim(1, 100)
plt.ylim(0, 15)

# Añadir cuadrícula y leyenda
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend(fontsize=11, loc='upper left')

# Mostrar el gráfico
plt.tight_layout()
plt.show()