def secuencia_collatz(n):
    if n <= 0:
        return "Por favor, introduce un número entero positivo."
    
    secuencia = [n]
    
    # El bucle se detiene cuando llegamos a 1
    while n > 1:
        if n % 2 == 0:
            n = n // 2  # División entera si es par
        else:
            n = 3 * n + 1  # Regla 3n + 1 si es impar
        secuencia.append(n)
        
    return secuencia

# --- Prueba del código ---
numero_inicial = 7
resultado = secuencia_collatz(numero_inicial)

print(f"Secuencia de Collatz para {numero_inicial}:")
print(resultado)
print(f"Tomó {len(resultado) - 1} pasos llegar al 1.")