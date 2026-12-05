main():

    Mostrar "Ingresa el total de la cuenta: ";
    Leer subtotal;

    Mostrar "Ingresa el porcentaje de propina: ";
    Leer porc_propina;

    Mostrar "Ingresa el numero de personas";
    Leer personas;

    Si (total_cuenta <= 0) o (personas < 1) entonces:
        Mostrar "Error: Monto no valido o personas no validas";
    Sino
        propina = calcular_propina(subtotal, porcentaje)
        total = subtotal + propina
        monto_persona = total / personas

        Mostrar "EL total a pagar es {total:.2f}"
        Mostrar "Lo que cada personad debe pagar es {monto_persona:.2f}"

def calcular_propina(monto, porcentaje):
    return monto * (porcentaje / 100)



main()