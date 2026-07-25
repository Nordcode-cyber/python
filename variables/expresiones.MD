###                                               Variables

Como norma general, los programadores eligen nombres significativos para sus variables: esto permite documentar para que se usa la variable.
Los nombres de las variables pueden tener una longitud arbitraria. Pueden estar formados por letras y números, pero deben comenzar con una letra. Aunque es aceptable usar mayúsculas, por convención no lo hacemos. Si lo hace, recuerde que la distinción es importante: Bruno y bruno son dos variables diferentes.
El guion bajo ( ) también es legal y se utiliza a menudo para separar nombres con múltiples palabras, como mi nombre o precio del café colombiano. Si intenta darle a una variable un nombre ilegal, obtendrá un error de sintaxis.

###                                              Evaluar expresiones
Una expresión es una combinación de valores, variables y operadores. Si teclea una expresión en la linea de comandos, el interprete la evalúa
 y muestra el resultado:
>>> 1 + 1
2
Un valor, y también una variable, se considera una expresión por s mismo.
>>> 17
17
>>> x
2
Para complicar las cosas, evaluar una expresión no es del todo lo mismo que
imprimir un valor.
>>> mensaje = "Que onda?"
>>> mensaje
"Que onda?"
>>> print mensaje
Que onda?
###                                             mostrar en pantalla

Cuando Python muestra el valor de una expresión, usa el mismo formato usted usaría para introducir un valor. En el caso de las cadenas, eso sígnica que incluye las comillas. Pero la sentencia print imprime el valor de la expresión, lo que en este caso es el contenido de la cadena.

