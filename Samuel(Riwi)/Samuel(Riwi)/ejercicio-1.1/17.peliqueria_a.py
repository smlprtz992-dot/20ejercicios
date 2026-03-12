total_dia = 0
cnt_corte     = 0
cnt_cepillado = 0
cnt_tintura   = 0

for i in range(1, 8):
    print(f"\n--- Cliente {i} ---")
    nombre   = input("Nombre: ")
    servicio = input("Servicio (corte / cepillado / tintura): ").strip().lower()
    valor    = int(input("Valor pagado: $"))

    total_dia += valor

    if servicio == "corte":
        cnt_corte += 1
    elif servicio == "cepillado":
        cnt_cepillado += 1
    elif servicio == "tintura":
        cnt_tintura += 1
    else:
        print("Servicio no reconocido.")

print("\n===== CIERRE DEL DÍA =====")
print(f"Total del día:      ${total_dia:,}")
print(f"Cortes:             {cnt_corte}")
print(f"Cepillados:         {cnt_cepillado}")
print(f"Tinturas:           {cnt_tintura}")

if cnt_corte >= cnt_cepillado and cnt_corte >= cnt_tintura:
    mas_solicitado = "corte"
elif cnt_cepillado >= cnt_tintura:
    mas_solicitado = "cepillado"
else:
    mas_solicitado = "tintura"

print(f"Más solicitado:     {mas_solicitado}")