def main():
    subtotal = float(input("Total de la cuenta (USD): "))

    if subtotal <= 0:
        print("Error: Monto inválido.")
    else:
        porcentaje_propina = int(input("Propina (%): "))
        personas = int(input("Personas: "))

        if personas < 1:
            print("Error: Cantidad de personas no válido.")
        else:
            monto_propina = calcular_propina(subtotal, porcentaje_propina)
            total = subtotal + monto_propina
            monto_persona = total / personas
            print(f"Propina: ${monto_propina:.2f}")
            print(f"Total con propina: ${total:.2f}")
            print(f"Cada persona paga: ${monto_persona:.2f}")


def calcular_propina(total, porcentaje):
    return total * porcentaje / 100

if __name__ == "__main__":
    main()