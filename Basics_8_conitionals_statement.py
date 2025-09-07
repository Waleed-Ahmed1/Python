# when you have many conditions and you want to check many conditions and run only one conditions then use conditional statement
# 1.  Simple Conditional Statements

waleed = True 
ali = True
h = 35

if waleed:   # This run when this condition is true ( so waleed = True)
    print("Hello")

elif ali: # Use many elif conditions if (if condition) false so check all elif in sequqence and if all false then run else 
    print("Ali Running")

elif h == 34 and h > 33: # using and or or to check multiple condtions in this
    print("H run")

else:         # Else Run when if and elif are not true 
    print("Else Run")




# 2. Nested Conditional Statement
# This involves that in if elif and else apply another if elif and else inside this 
# Usefulness: Essential for modeling decision trees where the evaluation of one condition leads to checking another set of conditions

marks =34
if marks > 10:
    print("Marks is Greater than 10")
    if marks >40:
        print("Marks is Greater than 20")
    elif marks ==34:
        print("Marks is equal to 34")
    else:
        print("Marks is less than 40") 



# 3. using all() and any() built in functions
# use this in conditions to check all elements and any(any 1) elements is true/false (mainly work in lists e.t.c)

a = [12,234,45,45]
b= [-23,45,87]

if all(n > 0  for n in a): # Simply apply all so check all items in this and use (for n in a : means a values in loop give to n and a chcek conditons)
    print("ALL VALUES IS GREATER THAN 0")


if any(n < 0 for n in b): # any condition check only one are valid in this condition so it retrun true
    print("Some value is negative")

# Question make a program take a list from user and check this is all positive number or not(using all or any built-in functions?



# 4. Conditional Expressions (Ternary Operator)
# The ternary operator is just a short shortcut in Python to do this in a single line, instead of writing a longer if and else block.
# Working on simple condition true or false or basic condition

# value_if_yes  if  your_condition  else  value_if_no

m = 34
status = "Pass" if marks != 34 else "Fail"
print(status)

# first write what value you want to print when true then if condition and then else when first condtion is false

waleed = int(input("Enter Your Marks : "))
marks = "Good" if waleed > 22 else "Fail"
print(marks)


marks  = int(input("Enter Your Marks : "))
# pass is value when condition is true then print and else fail is print
m = "Pass" if m >= 33 else "Fail"
print(m)




# Exercide Code with Mosh

price = 10000000
good_credit = True

if good_credit:
    down_payment = 0.1 * price

else:
    down_payment = 0.2 * price

print(f"Down Payment is {down_payment}")