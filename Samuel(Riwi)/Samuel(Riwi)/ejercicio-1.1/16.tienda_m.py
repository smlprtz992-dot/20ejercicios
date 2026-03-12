total_alimento  = 0
total_juguete   = 0
total_accesorio = 0

for i in range(1, 11):
    print(f"\n--- Venta {i} ---")
    categoria = input("Categoría (alimento / juguete / accesorio): ").strip().lower()
    valor     = int(input("Valor de la compra: $"))

    if categoria == "alimento":
        total_alimento += valor
    elif categoria == "juguete":
        total_juguete += valor
    elif categoria == "accesorio":
        total_accesorio += valor
    else:
        print("Categoría inválida, venta no registrada.")

print("\n===== VENTAS POR CATEGORÍA =====")
print(f"Alimento:   ${total_alimento:,}")
print(f"Juguete:    ${total_juguete:,}")
print(f"Accesorio:  ${total_accesorio:,}")

if total_alimento >= total_juguete and total_alimento >= total_accesorio:
    ganadora = "alimento"
elif total_juguete >= total_accesorio:
    ganadora = "juguete"
else:
    ganadora = "accesorio"

print(f"\nCategoría con más ventas: {ganadora}")