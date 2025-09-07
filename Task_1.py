# Make a program that presents a useable menu of the model;

# 1. Input numbers(take any number of variables)
# 2. Choose operator to perform (+, -, /, x) And output the result of a specific operator chosen by the user
# 3. Use a loop to make the menu run until the user presses "Q" or "q" ?

while True:
    a = int(input("Enter a Number 1 : "))
    b = int(input("Enter a Number 2 : "))
    op = input("Select Operation You want to perfrom(+/-*exit) : ")

    if op == '+':
        print("The Sum is : ",a+b)
    elif op == '-':
        print("The Substraction is : ",a-b)
    elif op == '/' and b != 0:
        print("The Division is : ",a/b)
    elif op == '*':
        print("The Multiplication is : ",a*b)
    elif op == 'exit':
        print("Okie Quitted")
        break
    else:
        print("Invalid Error !\nTake some Rest and Try Again !")