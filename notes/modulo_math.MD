###                             math Funciones matemáticas

Este módulo proporciona acceso a las funciones matemáticas definidas en el estándar de C.

Estas funciones no pueden ser usadas con números complejos; usa las funciones con el mismo nombre del módulo cmath si requieres soporte para números complejos. 
La distinción entre las funciones que admiten números complejos y las que no se hace debido a que la mayoría de los usuarios no quieren aprender tantas matemáticas,
 como se requiere para comprender los números complejos. Recibir una excepción en lugar de un resultado complejo permite la detección temprana del número complejo
 inesperado utilizado como parámetro, de modo que el programador pueda determinar cómo y porqué se generó en primer lugar.

####                            Teoría de números, y funciones de representación

`math.factorial(x)` *Retorna el factorial de x, como numero entero, lanza una excepción `ValueError` si x no es un entero o es negativo*
`math.gcd(a, b)` *Retorna el máximo común divisor de los números enteros a y b. Si a o b son distintos de cero, el valor de gcd(a, b) es el mayor entero positivo que divide a ambos, a y b.*
`math.isqrt(n)` *Retorna la raíz cuadrada del número entero no negativo n. Es el resultado de aplicar la función suelo al valor exacto de la raíz cuadrada de n, o de forma equivalente,
el mayor entero a tal que a² ≤ n.*

######                          Funciones logarítmicas y exponenciales
`math.exp(x)` *Retorna e elevado a la x potencia, dónde e = 2.718281… es la base de los logaritmos naturales. Esto generalmente es más preciso que math.e ** x o pow(math.e, x).*
`math.log(x[, base])` *Con un argumento, retorna el logaritmo natural de x (en base e). Con dos argumentos, retorna el logaritmo de x en la base dada, calculado como log(x)/log(base).*
`math.log2(x)` *Retorna el logaritmo en base 2 de x. Esto suele ser más preciso que log(x, 2).*