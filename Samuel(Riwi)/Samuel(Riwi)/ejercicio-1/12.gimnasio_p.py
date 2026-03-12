bajo = 0
medio = 0
alto = 0

for i in range(1, 6):
    print(f"\n--- Persona {i} ---")
    nombre = input("Nombre: ")
    dias   = int(input("Días asistidos: "))
    mins   = int(input("Minutos promedio por día: "))

    if dias < 3:
        clasificacion = "bajo compromiso"
        bajo += 1
    elif dias <= 4:
        clasificacion = "compromiso medio"
        medio += 1
    else:
        clasificacion = "compromiso alto"
        alto += 1

    print(f"{nombre} → {clasificacion}")

print("\n===== RESUMEN =====")
print(f"Bajo compromiso:   {bajo} persona(s)")
print(f"Compromiso medio:  {medio} persona(s)")
print(f"Compromiso alto:   {alto} persona(s)")