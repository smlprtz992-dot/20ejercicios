capacidad = int(input("Capacidad total de la sala: "))

ninos = 0
adultos = 0
mayores = 0
ingresados = 0

while ingresados < capacidad:
    print(f"\nPersona {ingresados + 1} de {capacidad}")
    edad = int(input("Edad: "))

    if edad <= 12:
        print("→ niño")
        ninos += 1
    elif edad <= 59:
        print("→ adulto")
        adultos += 1
    else:
        print("→ adulto mayor")
        mayores += 1

    ingresados += 1

print("\n===== RESUMEN DE LA SALA =====")
print(f"Total ingresados:  {ingresados}")
print(f"Niños:             {ninos}")
print(f"Adultos:           {adultos}")
print(f"Adultos mayores:   {mayores}")

if ingresados == capacidad:
    print("La sala se llenó completamente.")
else:
    print(f"La sala no se llenó. Quedaron {capacidad - ingresados} lugar(es) vacío(s).")