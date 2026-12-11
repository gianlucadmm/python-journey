productos = {"Teclado": 25, "Mouse": 10, "Destornillador": 15, "Bombillo": 5}

producto = input("Producto: ").strip().title()
if producto in productos:
    print(f"Producto: {producto} | Precio: ${productos[producto]}")
else:
    print("No existe")