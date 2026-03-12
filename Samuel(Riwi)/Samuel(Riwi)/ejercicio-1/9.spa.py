servicio = input("¿Qué servicio deseás? ").strip().lower()

if servicio in ["masaje", "facial", "manicure"]:
    print(f"El servicio '{servicio}' está disponible. ¡Podés reservarlo!")
else:
    print(f"Lo sentimos, '{servicio}' no está disponible.")