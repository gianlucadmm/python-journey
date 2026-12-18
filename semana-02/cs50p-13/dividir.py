try:
    x = float(input("Que es x? "))
    y = float(input("Que es y? "))
except ValueError:
    print("Numero no valido")
except ZeroDivisionError:
    print("La division por cero no existe")
else:
    print(f"{x} / {y} = {x / y}")