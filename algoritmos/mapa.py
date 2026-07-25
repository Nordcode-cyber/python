import matplotlib.pyplot as plt

fig, ax = plt.subplots()
dias = ['L', 'M', 'X', 'J', 'V', 'S', 'D']
plt.title('Visualización de la Temperatura', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Dias de la semana', fontsize=12)
plt.ylabel('Temperatura', fontsize=12)
temperaturas = {'Buenos Aires':[25.5,26.5, 27, 28.5, 29, 29.5, 30.5], 'Mendoza':[24.5, 25, 25.7, 26, 26.5, 24.5, 25.3], 'Cordoba':[22.4,23.7,23.2,23.6,24,24.7,25],'San Luis':[21.23,23.2,22,22.8,24,24.3,25]}
ax.plot(dias, temperaturas['Buenos Aires'], marker = 'o',color='darkblue',linewidth=1.5,label='Buenos Aires')
ax.plot(dias, temperaturas['Mendoza'], marker = 'o',color='green',linewidth=1.5,label='Mendoza')
ax.plot(dias, temperaturas['Cordoba'], marker = 'o',color='orange',linewidth=1.5,label='Cordoba')
ax.plot(dias, temperaturas['San Luis'], marker = 'o',color='brown',linewidth=1.5,label='San Luis')
plt.legend(loc='upper left', fontsize=11, frameon=True, shadow=True)
# Añadir una cuadrícula de fondo para mejor lectura
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()