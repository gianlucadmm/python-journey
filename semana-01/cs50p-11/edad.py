edad = int(input("Edad: "))

if edad < 0:
    print("Error: edad inválida")
elif edad < 13:
    print("Niño")
elif edad < 18:
    print("Adolescente")
elif edad < 65:
    print("Adulto")
else:
    print("Adulto mayor")