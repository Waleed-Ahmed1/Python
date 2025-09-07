# Comparison Opeartor
# Comparison operators are used to compare two values and determine the relationship between them. 

# 1. == Equal to  (Simple Equal = to is (Assignment Operator) help to assign value that is in the right side of the operator)
# 2. != Not Equal to
# 3. Greater than
# 4. Less than
# 5. Greater than or Equal to 
# 6. Less than or Equal to

marks = int(input("Enter Your Marks : "))
if marks >= 33 and marks <= 50: # Use 5 and 6 comparison operator
    print("PAss and grade A")

elif marks > 44 and marks < 56: # Use 3 and 4 Comparison operator
    print("Pass and grade B")

elif marks == 100 and marks !=99:  # Use 1 and 2 Comparison Operator
    print("Pass and grade F")

else:
    print("All comparison operator not running.")
 

# Exercise Code with mosh

name  = input("Enter a Name : ")
if len(name) < 3:
    print("Name must be atleast 3 characters Long !")
elif len(name) > 50:
    print("Name Maximum Limit is 50 characters Long !")
else:
    print("Name is Good")