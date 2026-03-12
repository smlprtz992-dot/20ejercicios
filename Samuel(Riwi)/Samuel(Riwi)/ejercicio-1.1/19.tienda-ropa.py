cnt_agotado = 0
cnt_bajo    = 0
cnt_normal  = 0

for i in range(1, 11):
    print(f"\n--- Producto {i} ---")
    nombre   = input("Nombre: ")
    cantidad = int(input("Cantidad disponible: "))

    if cantidad == 0:
        estado = "agotado"
        cnt_agotado += 1
    elif cantidad <= 5:
        estado = "stock bajo"
        cnt_bajo += 1
    else:
        estado = "stock normal"
        cnt_normal += 1

    print(f"Estado: {estado}")

print("\n===== INVENTARIO CRÍTICO =====")
print(f"Agotados:      {cnt_agotado}")
print(f"Stock bajo:    {cnt_bajo}")
print(f"Stock normal:  {cnt_normal}")