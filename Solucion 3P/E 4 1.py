def crear_matriz(f, c):
    matriz = []
    for i in range(f):
        fila = []
        for i in range(c):
            fila.append(0)
        matriz.append(fila)
    return matriz


def secuencia(matriz):
    c = 1
    n = len(matriz)

    for i in range(n):
        for j in range(n):
            if i % 2 == 0:
                matriz[i][j] = c
            else:
                matriz[i][n-1-j] = c
            c += 1
    return matriz

def mostrar_matriz(matriz):
    for i in range(len(matriz)):
        for elemento in matriz[i]:
            print(elemento, end='\t')
        print()

#[[1, 3, 1], [3, 2, 1], [2, 7, 0]]


'''
[1, 2, 3, 4, 5]
[0, 0, 0, 0, 0]
[11, 12, 13, 14, 15]
[0, 0, 0, 0, 0]
[21, 22, 23, 24, 25]
'''

n = 5

matriz = crear_matriz(n, n)
secuencia(matriz)

for elemento in matriz:
    print(elemento)

mostrar_matriz(matriz)