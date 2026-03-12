TARIFAS = {"basico": 50000, "premium": 90000, "familiar": 130000}

total_recaudado = 0
cnt_basico   = 0
cnt_premium  = 0
cnt_familiar = 0
cant_socios  = 0

while True:
    print(f"\n--- Socio {cant_socios + 1} ---")
    nombre = input("Nombre (o 'fin' para cerrar): ").strip()
    if nombre.lower() == "fin":
        if cant_socios < 2:
            print("Registrá al menos 2 socios.")
            continue
        break

    edad = int(input("Edad: "))
    plan = input("Plan (basico / premium / familiar): ").strip().lower()

    if plan not in TARIFAS:
        print("Plan inválido.")
        continue

    valor = TARIFAS[plan]
    total_recaudado += valor
    cant_socios += 1

    if plan == "basico":
        cnt_basico += 1
    elif plan == "premium":
        cnt_premium += 1
    else:
        cnt_familiar += 1

    if edad < 18:
        print(f"Registro juvenil — {nombre} inscrito en plan {plan}: ${valor:,}")
    elif edad >= 60:
        print(f"Beneficio senior — {nombre} inscrito en plan {plan}: ${valor:,}")
    else:
        print(f"{nombre} inscrito en plan {plan}: ${valor:,}")

print("\n===== RESUMEN DE MEMBRESÍAS =====")
print(f"Total recaudado:  ${total_recaudado:,}")
print(f"Plan básico:      {cnt_basico} socios")
print(f"Plan premium:     {cnt_premium} socios")
print(f"Plan familiar:    {cnt_familiar} socios")

if cnt_basico >= cnt_premium and cnt_basico >= cnt_familiar:
    mas_vendido = "basico"
elif cnt_premium >= cnt_familiar:
    mas_vendido = "premium"
else:
    mas_vendido = "familiar"

print(f"Plan más vendido: {mas_vendido}")