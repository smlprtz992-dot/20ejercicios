print("primera hora: $5000")
print("horas adicionales: $3000")
hora_a = 3000
hora = 2000


horas_parqueo = int(input("horas de parqueo: "))

if horas_parqueo == 1:
    hora = 5000 
    print(f"horas de parqueo: 1")
    print(f"total: $5000") 

elif horas_parqueo > 1:
    horas_parqueo * hora_a + hora
    print(f"horas de parqueo: {horas_parqueo}")
    print(f"total: {horas_parqueo*hora_a+hora}") 
    
else:
    print("debe ingresar un numero entero")
    
   
    