def es_par(n):
    return n % 2 == 0

numero = int(input("Numero: "))

if es_par(numero):
    print("par")
else:
    print("impar")