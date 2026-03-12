coffee_p = 4000
Tea_p = 3500
juice_p = 5000

coffee_t = 0
Tea_t = 0
juice_t = 0

cond = False 


while not cond:

    print("\n----MENU----")
    print("1. coffee: $4000")
    print("2.Tea: $3500")
    print("3. juice: $5000")
    print("4. buy")

    op = int(input("what do you want?: "))

    if op == 1:
      ped = int(input("how many do you want?: "))
      coffee_t = coffee_p * ped
    
    elif op == 2:
      ped = int(input("how many do you want?: "))
      Tea_t = Tea_p * ped
    
    elif op == 3:
      ped = int(input("how many do you want?: "))
      juice_t = juice_p * ped
    
    elif op == 4: 
      print("\n----ACCOUNT----")
      print(f"coffe: ${coffee_t}")
      print(f"Tea:   ${Tea_t}")
      print(f"juice: ${juice_t}")
      print(f"total: ${coffee_t+Tea_t+juice_t}")
      break
 
    else:
     print("invalid option")



