'''
29. Idem para que la salida sea:
    0   1
    1   1 2
    2   1 2 3
    3   1 2 3 4
    4   1 2 3 4 5   Para n = 5
        
        0 1 2 3 4
    
    for empieza por defecto desde 0 hasta la condicion
    while i < n:
    for i in range(n)
'''

def secuencia(n):
    for i in range(n):
        for j in range(i + 1):
            print(j + 1, end = ' ')
        print() #@@@

secuencia(5)
