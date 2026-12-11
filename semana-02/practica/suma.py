number_list = []
while True:
    answer = input("Numero: ").strip()
    if answer.lower() == "fin":
        break
    else:
        number_list.append(float(answer))

if len(number_list) == 0:
    print("Sin datos")
else:
    cantidad_numeros= len(number_list)
    suma = sum(number_list)
    promedio = suma / cantidad_numeros
    print(f"La cantidad de numeros ingresados es: {cantidad_numeros}")
    print(f"La suma de los numeros ingresados es: {suma:.2f}")
    print(f"El promedio de los numeros ingresados es: {promedio:.2f}")
