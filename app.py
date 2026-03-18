#EJERCICIO 1
print("Hola mundo desde Python!!")
#Variables en python
#Enteros
edad = 20
#float
precio = 50.5
#str
nombre = "Bruno Diaz"
#bool
bandera = True
#Salida
print("Nombre: ",nombre)
print("Edad:",edad)
print("Precio:"+ str(precio))

#EJERCICIO 2
#Entrada
nombre = input("Indroduce tu nombre:")
print("Hola " +nombre)

#Entrada de datos
num1 = input("Ingrese el primer numero: ")
num2 = input("Ingrese el segundo numero: ")
# Conversion de str a init, str a float, str a float
suma = float(num1) + float(num2)
print("la suma es: ", suma)

#EJERCICIO 3
curso ="python para iniciantes"
#Metodos
print(curso.upper())
print(curso)
print(curso.lower())
print(curso.capitalize())

#Busquedas
print(curso.find("h"))
print(curso.find("cia"))

#Reemplazos
print(curso.replace("para","FOR"))
print(curso)

#Operador
print("para" in curso)

#EJERCICIO 4
#Operaradores matematicos
print(10 + 5)
print(10 - 5)
print(10 * 5)
print(10 / 5)

#Division entera
print(10 // 4)

#Modulo - residuo
print(10 % 3)
#Exponente
print(2 ** 4)

x = 10
x = x + 5
print(x)
#Operador de asignacion compacto
y = 20
y += 5
print(y)

# Precedencia
x = 10 + 3 * 2
print(x)

#EJERCICIO 5
#Expresiones booleanas True o False
# >, >=, <,<=, ==,!= 
x = 3 > 2
print(x)
x = 5 == 3
print(x)
x = 5 != 3
print(x)
#Operadores logicos
# and,or, not, op, 
precio = 25
print(precio > 20 and precio < 30 )
precio = 5
print(precio > 20 or precio < 30 )
print(not precio > 10)

#EJERCICIO 6
#Sentencias 
temperatura = int(input("Indica la temperatura: "))
if temperatura < 28:
    print("Esta haciendo calor")
else:
    print("hace frio")
    
if temperatura > 28:
    print("Esta haciendo calor")
elif temperatura > 20:
    print("Es un dia agradable")
elif temperatura > 10:
    print("Hace un poco de frio")
else:
    print("hace frio , brrrr")            
print("Proceso concluido")

#EJERCICIO 7
#BUCLES
contador = 12
while (contador <= 20):
    print(contador)
    contador += 1
    
i = 1
while (i <= 10):
    print(i * "#")
    i +=1
    
#EJERCICIO 8
#Listas
frutas = [ 'Manzana','Fresa','Naranjas','Pera','Maracuya']
print(frutas)
print(frutas[0])
print(frutas[4])
print(frutas[-2])
print(frutas[1:4])


#EJERCICIO 9
#Adicionar elementos a una lista
numeros.append(6)
print(numeros)
#Insertar elementos en una posicion determinada
numeros.insert(0,-1)
print(numeros)

numeros.insert(1,0)
print(numeros)

#Eliminar elemento
numeros.remove(1)
print(numeros)

#Verificar si un elemento se encueentra en la lista
print(8 in numeros)

#tamaño de lista
print(len(numeros))
#Elimina el contenido de la lista
numeros.clear()
print(numeros)

#EJERCICIO 10
#Objetos range
numeros = range(5)
print(numeros)

for item in numeros:
    print(item)
    
for item in range(5,10):
    print(item)
    
for item in range(10,20,2):
    print(item)
    
    
#EJERCICIO 11
#Tuplas (inmutables)
numeros = (1,2,5,4,5,6)
#Imprimiento un elemento
print(numeros[3])
#Ocurrencia
print(numeros.count(5))

print(numeros.index(5))

#EJERCICIO 12
#Diccionarios -> Almacen a pares de clave-valor
mi_diccionario = {'nombre':'Bruno Diaz', 'edad':25,'ciudad':'La Paz'}
print(mi_diccionario)

#Acceder a un valor
print(mi_diccionario['nombre'])
print(mi_diccionario['ciudad'])

#Agrega elementos
mi_diccionario['profesion'] = 'Ingeniero'
print(mi_diccionario)

#Eliminar un elemento
del mi_diccionario['ciudad']
print(mi_diccionario)

#Obtener claves del diccionario
print(mi_diccionario.keys())

#Obtener valores del diccionario
print(mi_diccionario.values())

#Verificar si una clave existe
if'edad' in mi_diccionario:
    print("Clave encontrada")

#Recorrido de um diccionario
for clave, valor in mi_diccionario.items():
    print("Clave: ",clave, " [Valor:],valor")
    
#EJERCICIO 13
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
