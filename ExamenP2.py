def suma(lista, pi, pf):

    if lista[0] == pf:
        return 0

    if lista[0] == pi:
        return suma(lista[1:], pi, pf)
    return lista[0] + suma(lista[1:], pi, pf)

n = int(input("Ingrese cantidad de numeros: "))
numeros = []

for i in range(n):
    numeros.append(int(input("Ingrese numero: ")))

pi = int(input("Ingrese posicion inicial: "))
pf = int(input("Ingrese posicion final: "))

inicio = numeros.index(pi)

print("Resultado:", suma(numeros[inicio:], pi, pf))