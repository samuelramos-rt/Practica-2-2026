'''
23. Mostrar si un número natural N es primo o no

Procedimiento:

    pedir al usuario que ingrese un numero
    calcular si el numero que a ingresado es primo o no 
    mostramos el resultado (es primo, no es primo)

5 divisores son 1, 5 
'''

def calcula_primo(n):
    contador = 0
    for i in range(1, n+1):
        if n%i == 0:
            contador += 1

    if contador == 2:
        return 'es primo'
    else:
        return ' no es primo'


print("Programa que verifica si un numero es primo\n")

n = int(input("ingrese un numero "))
numero_primo = calcula_primo(n)
print(numero_primo)