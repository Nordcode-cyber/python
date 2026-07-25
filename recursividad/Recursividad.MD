###                               Métodos Recursivos

Un método recursivo es un método que se invoca a sí mismo de forma directa o indirecta. En recursión directa, el código del método f() 
contiene una sentencia que invoca a f(), mientras que en recursión indirecta, el método f() invoca a un método g() que a su vez invoca al método
p(), y así sucesivamente hasta que se invoca de nuevo al método f().
Un requisito para que un algoritmo recursivo sea correcto es que no genere una secuencia infinita de llamadas sobre sí mismo. 
Cualquier algoritmo que genere una secuencia de este tipo no puede terminar nunca. En consecuencia la definición recursiva debe incluir,
 una condición de salida, que se denomina componente base, en el que f(n) se defina directamente (es decir, no
recursivamente) para uno o más valores de n.
En definitiva, debe existir una “ forma de salir” de la secuencia de llamadas recursivas.
