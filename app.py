#Funciones - Son bloques de codigo que realiza una tarea especifica y que son reutilizables

#Funcion sin parametros ni devolucion de valor
def saludar():
    print("Hola, bienvenidos al curso de Python")
    
#Funcion con parametros
def saludo(nombre):
    print("Hola "+nombre+" bienvenidos a clases")
    
#Funcion que devuelve valores
def suma(a, b):
    return a + b 
#Establecer valores por defecto para los paramentros de una funcion
def bienvenida(nombre="Estudiante"):
    print("bienvenida ",nombre)
#Llamada a la funcion 
bienvenida()
bienvenida("Susana")
#Llamada a la funcion
resultado = suma(10,20)
print("La suma es:",resultado)

#FUNCION CON ARGUMENTO DE VARIABLES
def sumador(*args):
    return sum(args)
#LLAMADA A LA FUNCION
print(sumador(1,2,3,4,5))
print(sumador(4,5,6))
