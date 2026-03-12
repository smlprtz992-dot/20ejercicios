TARIFAS = {"carro": 4000, "moto": 2000}

total_recaudado = 0
cant_carros = 0
cant_motos = 0
max_pago = 0
max_placa = ""

for i in range(1, 9):
    print(f"\n--- Vehículo {i} ---")
    placa = input("Placa: ").upper()
    tipo  = input("Tipo (carro / moto): ").strip().lower()
    horas = int(input("Horas parqueado: "))

    if tipo not in TARIFAS:
        print("Tipo inválido.")
        continue

    pago = TARIFAS[tipo] * horas
    total_recaudado += pago

    if tipo == "carro":
        cant_carros += 1
    else:
        cant_motos += 1

    if pago > max_pago:
        max_pago  = pago
        max_placa = placa

    print(f"Total a pagar: ${pago:,}")

print("\n===== RESUMEN =====")
print(f"Total recaudado:  ${total_recaudado:,}")
print(f"Carros:           {cant_carros}")
print(f"Motos:            {cant_motos}")
print(f"Mayor pago:       {max_placa} con ${max_pago:,}")