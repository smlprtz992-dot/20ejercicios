suma_promedios = 0
cant_estudiantes = 0
cnt_bajo  = 0
cnt_medio = 0
cnt_alto  = 0
mejor_nombre = ""
mejor_prom   = -1

while True:
    print(f"\n--- Estudiante {cant_estudiantes + 1} ---")
    nombre    = input("Nombre (o 'fin' para cerrar): ").strip()
    if nombre.lower() == "fin":
        if cant_estudiantes < 2:
            print("Registrá al menos 2 estudiantes.")
            continue
        break

    sp = float(input("Nota speaking  (0-100): "))
    li = float(input("Nota listening (0-100): "))
    re = float(input("Nota reading   (0-100): "))

    promedio = (sp + li + re) / 3
    cant_estudiantes += 1
    suma_promedios += promedio

    if promedio < 60:
        nivel = "bajo"
        cnt_bajo += 1
    elif promedio < 80:
        nivel = "medio"
        cnt_medio += 1
    else:
        nivel = "alto"
        cnt_alto += 1

    if promedio > mejor_prom:
        mejor_prom   = promedio
        mejor_nombre = nombre

    print(f"Promedio: {promedio:.1f} → nivel {nivel}")

prom_grupo = suma_promedios / cant_estudiantes

print("\n===== RESULTADOS DEL CURSO =====")
print(f"Promedio del grupo: {prom_grupo:.1f}")
print(f"Mejor estudiante:   {mejor_nombre} ({mejor_prom:.1f})")
print(f"Nivel bajo:         {cnt_bajo}")
print(f"Nivel medio:        {cnt_medio}")
print(f"Nivel alto:         {cnt_alto}")