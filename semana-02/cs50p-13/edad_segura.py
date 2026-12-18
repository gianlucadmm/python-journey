while True:
    try:
        edad = int(input("Edad: "))
        break
    except ValueError:
        print("Ingresa una edad valida")

print(f"Edad: {edad}")