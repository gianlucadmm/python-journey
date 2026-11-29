def main():
    nombre = input("Cual es tu nombre? ").strip().title()
    edad = int(input("Cual es tu edad? "))
    saludo(nombre, edad)

def saludo(name="John", age=21):
    print(f"Hola {name}, el próximo año tendrás {age + 1} años.")

main()