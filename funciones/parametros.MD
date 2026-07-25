###                                       Parámetros y Argumentos

Algunas de las funciones internas que hemos usado precisan de argumentos, los valores que controlan como la función lleva a cabo su tarea. 
Por ejemplo, si desea encontrar el seno de un numero, tiene que indicar de que numero se trata.
Así pues, sin toma como argumento un valor numérico. Algunas funciones toman mas de un argumento, como pow, que toma dos argumentos: la base y el exponente.
 Dentro de la función, los valores que se le han pasado se asignan a variables llamadas parámetros.
He aquí un ejemplo de una función definida por el usuario, que toma un parámetro:
```def imprimeDoble(paso):```
     ```print paso, paso```
Esta funcion toma un unico argumento y se lo asigna a un parametro llamado paso. El valor del parametro (en este punto todavia no tenemos ni idea de cual
sera) se imprime dos veces, seguido por un caracter de nueva linea. El nombre paso se eligio para sugerir que el nombre que le de a un parametro depende de
usted, pero en general es mejor que elija un nombre mas ilustrativo que paso.