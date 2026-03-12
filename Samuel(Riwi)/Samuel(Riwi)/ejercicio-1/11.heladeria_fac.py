precios = {"cono": 3000, "vaso": 4000, "banana split": 9000}

total_dia = 0
clientes = 0
contadores = {"cono": 0, "vaso": 0, "banana split": 0}

while True:
    print("\n--- Nuevo cliente (o escribí 'salir' para cerrar) ---")
    producto = input("Producto (cono / vaso / banana split): ").strip().lower()

    if producto == "salir":
        break

    if producto not in precios:
        print("Producto no válido.")
        continue

    cantidad = int(input("Cantidad: "))
    subtotal = precios[producto] * cantidad
    total_dia += subtotal
    clientes += 1
    contadores[producto] += cantidad

    print(f"Total cliente #{clientes}: ${subtotal:,}")

print("\n===== RESUMEN DEL DÍA =====")
print(f"Total vendido:       ${total_dia:,}")
print(f"Clientes atendidos:  {clientes}")

mas_pedido = max(contadores, key=contadores.get)
print(f"Producto más pedido: {mas_pedido} ({contadores[mas_pedido]} unidades)")