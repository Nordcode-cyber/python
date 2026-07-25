import math
def nueva_linea():
    print(" ........................")
def tresLineas():
    nueva_linea()
    nueva_linea()
    nueva_linea()
print ( "primera Linea.")
tresLineas()
print ( "Segunda Linea.")
def imprimeDoble():
    print(math.pi)
    print(math.pi)
imprimeDoble()
def funcionDatos():
    print('¿Cual es tu edad?')
    edad = input()
   
    print('¿Cual es tu nombre?')
    nombre = input()
    print('¿Cual es tu apellido?')
    apellido = input()
    print('Tu edad es: ' + edad)
    print('Tu nombre es:  ' + nombre)
    print("tu  apellido es: "+apellido)
funcionDatos()
def cuadrado (x):
    cua = x*x
    return cua
y=cuadrado(5)
print (y)
for i in range(1,9):
    print (i)
