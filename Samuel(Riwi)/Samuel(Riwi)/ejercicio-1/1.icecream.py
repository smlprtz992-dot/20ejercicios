vanilla = 0
chocolate = 0
strawberry = 0

for i in range(0,5,1):

   print("\n----ICE CREAM PARLOR----")
   print("1. vanilla")
   print("2. chocolate")
   print("3. strawberry")

   op = int(input("\nchoose a flavor: "))

   if op == 1:
    vanilla = vanilla + 1
    
    
   elif op == 2:
    chocolate = chocolate + 1
    
    
   elif op == 3:
    strawberry = strawberry + 1
    
    
   else:
    print("\ninvalid option\n")

print("\n----NUMBER OF ICE CREAMS----")    
print(f"vanilla: {vanilla}") 
print(f"chocolate: {chocolate}")
print(f"strawberry: {strawberry}")   