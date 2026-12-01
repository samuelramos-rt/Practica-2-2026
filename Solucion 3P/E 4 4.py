def crear_matriz(f, c):
    matriz = []
    for i in range(f):
        fila = []
        for i in range(c):
            fila.append(0)
        matriz.append(fila)
    return matriz

def secuencia(matriz):
    n = len(matriz)
    c = 1
    for j in range(n):
        matriz[n - 1][j] = c
        c += 1

    vertical = True
    for i in range(n-1, 0, -1):
        if vertical:
            for k in range(i):
                matriz[i - 1 - k][i] = c
                c += 1
            for k in range(i):
                matriz[k][i - 1] = c
                c += 1
        else:
            for j in range(i):
                matriz[i][i-1-j] = c
                c += 1
            for j in range(i):
                matriz[i - 1][j] = c
                c += 1
        if vertical:
            #print(vertical)
            vertical = False
        
        else:
            #print(vertical)
            vertical = True

n = 5

matriz = crear_matriz(n, n)
secuencia(matriz)

for elemento in matriz:
    print(elemento)

'''
[25, 22, 21, 10, 9]
[24, 23, 20, 11, 8]
[17, 18, 19, 12, 7]
[16, 15, 14, 13, 6]
[1, 2, 3, 4, 5]
'''


# cadenas , vectores, matrices e3 4, matrices, e3 8, 
# matrices e4 2, matrices e4 5, (e6 3 - 8)
