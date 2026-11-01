'''
26. Calcular el número de combinaciones que se obtienen con m elementos tomados de un
    total de n.

Plantemiento:
    pedir al usiario que ingrese m y n
    calcular la combinatoria
    mostramos el resultado

Formula:
    C(m,n) = n!/(m!(n-m)!)



'''

def multiplicar(a, b):
    resultado = 0
    for i in range(b):
        resultado += a
    return resultado

def factorial(n):
    if n >= 0 and n == 1:
        return 1
    elif n < 0:
        return "El factorial no está definido para números negativos."
    else:
        resultado = 1
        for i in range(2, n + 1):
            resultado = multiplicar(resultado, i)
        return resultado

def combinatoria(m, n):
    if n>= m:
        res_n = factorial(n)
        res_m = factorial(m)
        res_n_m = factorial(n - m)

        resultado = res_n/(res_m*res_n_m)
        return resultado
    else:
        return 'no es valido'

m = int(input("\ningrese el valor de m: "))
n = int(input("ingrese el valor de n: "))
res_combinatoria = combinatoria(m, n)
print(f'el resultado de la combinatoria de m pon n es: {res_combinatoria}')