weight = int(input("Enter Weight  : "))
sym = input("Lb or Kg : ")

if sym.lower() == 'lb':
    print(F"{weight} Pounds is = {weight*0.453592} Kg's")

elif sym.lower() == 'kg':
    print(F"{weight} kg's is = {weight*2.20462} Kg's")

else:
    print("Something Wrong")
