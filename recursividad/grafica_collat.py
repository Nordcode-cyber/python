import matplotlib.pyplot as plt

def graficar_collatz(n):
    secuencia = [n]
    while n > 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        secuencia.append(n)
    
    # Crear el gráfico
    plt.figure(figsize=(10, 5))
    plt.plot(secuencia, marker='o', color='b', linestyle='-')
    plt.title(f"Órbita de Collatz para el número {secuencia[0]}")
    plt.xlabel("Número de pasos")
    plt.ylabel("Valor del número")
    plt.grid(True)
    plt.show()

# Probamos con el 27, que tiene un camino muy interesante
graficar_collatz(251)