precios = {"cafe": 4000, "capuchino": 7000, "pastel": 6000}

total_dia = 0
cliente = 1

while True:
    print(f"\n===== Cliente #{cliente} =====")
    print("Productos: cafe ($4.000) | capuchino ($7.000) | pastel ($6.000)")
    print("Escribí 'salir' para cerrar caja.\n")

    subtotal = 0

    while True:
        pedido = input("Producto (o 'listo' para cobrar): ").strip().lower()

        if pedido == "salir":
            print(f"\n--- Cierre de caja ---")
            print(f"Total del día: ${total_dia:,}")
            exit()

        if pedido == "listo":
            break

        if pedido not in precios:
            print("Producto no válido.")
            continue

        cantidad = int(input("Cantidad: "))
        subtotal += precios[pedido] * cantidad

    if subtotal > 20000:
        descuento = subtotal * 0.10
        total = subtotal - descuento
        print(f"Subtotal: ${subtotal:,}  →  Descuento 10%: -${descuento:,.0f}")
    else:
        total = subtotal

    print(f"Total cliente #{cliente}: ${total:,.0f}")
    total_dia += total
    cliente += 1
