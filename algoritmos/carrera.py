import matplotlib.pyplot as plt
import numpy as np

# Simulación de tiempo (segundos de la carrera de 100 metros)
# Supongamos que tardan unos 12 segundos
tiempo = np.linspace(0, 12, 50)

# Simulación de pulso cardíaco (BPM) de Mario y Pepe
# Ambos empiezan en reposo/calentamiento y sube la intensidad
pulso_mario = 80 + 8 * tiempo + np.sin(tiempo) * 3
pulso_pepe = 75 + 9 * tiempo + np.cos(tiempo) * 4
pulso_maria = 67 + 6 * tiempo + np.cos(tiempo) *2
pulso_nadia = 53 + 3 * tiempo + np.sin(tiempo) *5
# Crear el gráfico
plt.figure(figsize=(9, 5))

# Dibujar las líneas asignando color y etiqueta (label)
plt.plot(tiempo, pulso_mario, color='red', linewidth=2.5, label='Mario')
plt.plot(tiempo, pulso_pepe, color='dodgerblue', linewidth=2.5, label='Pepe')
plt.plot(tiempo, pulso_maria, color='green', linewidth=2.5, label='maria')
plt.plot(tiempo, pulso_nadia, color='limegreen', linewidth=2.5, label='nadia')
# Configurar títulos y etiquetas de los ejes
plt.title('Pulso Cardíaco durante los 100 Metros Llanos', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Tiempo (segundos)', fontsize=11)
plt.ylabel('Pulsaciones por Minuto (BPM)', fontsize=11)

# --- EL TRUCO DE LAS REFERENCIAS ---
# Esto lee los 'label' que pusimos en plt.plot y arma el cuadro de colores
plt.legend(loc='upper left', fontsize=11, frameon=True, shadow=True)

# Añadir una cuadrícula de fondo para mejor lectura
plt.grid(True, linestyle='--', alpha=0.6)

# Mostrar el gráfico
plt.tight_layout()
plt.show()