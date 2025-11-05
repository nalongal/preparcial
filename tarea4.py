#Definimos una funcion es_primo(n) que devuelva un booleano
def es_primo(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
#Pedimos un numero al usuario y mostramos si es primo o no
numero = int(input("Introduce un numero entero: "))
if es_primo(numero):
    print(f"El numero {numero} es primo.")
else:
    print(f"El numero {numero} no es primo.")   




#crearemos un programa que use funciones para calcular el salario neto dado un salario bruto y un porcentyaje de impuestos
def calcular_salario_neto(salario_bruto, porcentaje_impuestos):
    impuestos = salario_bruto * (porcentaje_impuestos / 100)
    salario_neto = salario_bruto - impuestos
    return salario_neto
salario_bruto = float(input("Introduce el salario bruto: "))
porcentaje_impuestos = float(input("Introduce el porcentaje de impuestos: "))
salario_neto = calcular_salario_neto(salario_bruto, porcentaje_impuestos)
print(f"El salario neto es: {salario_neto}")



