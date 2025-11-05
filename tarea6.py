#crearemos una tabla de multiplicar con un bucle doble 
numero = int(input("Introduce un numero para ver su tabla de multiplicar: "))
for i in range(1, 11):
    for j in range(1, 11):
        resultado = i * j
        print(f"{i} x {j} = {resultado}")
    print("")  # Línea en blanco entre tablas


#calcularemos el factorial de un numero con while
num = int(input("Introduce un numero para calcular su factorial: "))
factorial = 1
contador = 1
while contador <= num:
    factorial *= contador
    contador += 1
print(f"El factorial de {num} es: {factorial}")


#crearemos un programna con break y continue 
print("Numeros del 1 al 20, saltando multiplos de 3 y deteniendose en 15:")
for i in range(1, 21):
    if i % 3 == 0:
        continue
    if i == 15:
        break
    print(i)

