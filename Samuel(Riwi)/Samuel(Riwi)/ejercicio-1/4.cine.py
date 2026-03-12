

print("\n----$ENTRADAS----")
print("menores de 12 años:      $8000")
print("adultod de 12 a 59 años: $12000")
print("mayores de 60 años:      $9000")

age =int(input("digite su edad: "))

if age < 12:
    print("valor de la entrada: $8000")
    
elif 12 <= age <= 59:
    print("valor de entrada: $12000")
    
elif age >= 60:
    print("valor de entrada: $9000")