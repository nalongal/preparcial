#Escribiremos un programa que convierta grados farenheit a celsius y viceversa
def fahrenheit_to_celsius(fahrenheit):
    celsius = (fahrenheit - 32) * 5.0/9.0
    return celsius
def celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9.0/5.0) + 32
    return fahrenheit
temp_f = float(input("Introduce la temperatura en grados Fahrenheit: "))
temp_c = fahrenheit_to_celsius(temp_f)
print(f"{temp_f} grados Fahrenheit son {temp_c} grados Celsius.")

temp_c = float(input("Introduce la temperatura en grados Celsius: "))
temp_f = celsius_to_fahrenheit(temp_c)
print(f"{temp_c} grados Celsius son {temp_f} grados Fahrenheit.")



#Pediremos al usuario su nombre y edad
name = input("Introduce tu nombre: ")
age = input("Introduce tu edad: ")
#Mostramos un mensaje con ambos valores en una misma cadena formateada
print(f"Hola", str(name), "tienes", str(age), "años.")




#creamos una lista con las tres ultimas peliculas vistas y muestra la segunda
peliculas = ["Inception", "The Matrix", "Interstellar"]
print("La segunda pelicula que viste es:", peliculas[1])



#Pediremos al usuario una lista de numeros
numeros = input("Introduce una lista de numeros separados por comas: ")
numeros_lista = [float(numeros) for numeros in numeros.split(",")]
#Convertiremos todos sus elementos a cadenas de texto
numeros_cadenas = [str(numeros) for numeros in numeros_lista]
print("La lista de numeros como cadenas es:", numeros_cadenas)




