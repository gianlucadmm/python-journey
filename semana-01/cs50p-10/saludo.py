def main():
    name = input("Cual es tu nombre: ").strip().title()
    greeting(name)

def greeting(name):
    print(f"Hola, {name}.")

main()