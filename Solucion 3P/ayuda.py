vertical = True

for i in range(5):
    if vertical:
        print(vertical)
        vertical = False

    else:
        print(vertical)
        vertical = True


import random as rd
def llenar_matriz(k, w, f, c):
    if k < w:
        m = []
        for i in range(f):
            fila = []
            for j in range(c):
                n_random = rd.randint(k, w)
                fila.append(n_random)
            m.append(fila)
        return m
    else:
        print("error ")
        return

f = int(input("ingrese n fila"))
c = int(input("ingrese n columnas"))

matriz = llenar_matriz(5, 20, f, c)
for elemento in matriz:
    print(elemento)







