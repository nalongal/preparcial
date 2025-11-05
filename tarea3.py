#calcularemos el area de un triangulo usando variables base y altura
base = float(input("Introduce la base del triangulo: "))
altura = float(input("Introduce la altura del triangulo: "))
area = (base * altura) / 2
print("El area del triangulo es:", area)




#Determinaremos si un numero es par o impar sin usar if, solo con operadores
numero = int(input("Introduce un numero entero: "))
es_par = (numero % 2 == 0)
print(f"El numero {numero} es par: {es_par}")




#Escribiremos una expresion que sea true si una persona tiene entre 18 y 30 años
edad = int(input("Introduce tu edad: "))
rango_edad = range(18,31)
rango_edad = edad in rango_edad
print(f"¿Tienes entre 18 y 30 años? {rango_edad}")



#Mostraremos el resultado de la suma de x += y de x **= 2, y de x//= 3
x = 5
y = 3
x += y
x **= 2
x //= 3
print(x)


#Usaremos operadores logicos para determinar si una persona puede acceder a un descuento
#descuento: edad>25 o estudiante == true
edad = int(input("Introduce tu edad: "))
estudiante = input("¿Eres estudiante? (si/no): ")
puede_descuento = (edad > 25) or (estudiante == "si")
print(f"¿Puedes acceder al descuento? {puede_descuento}")

