# Logical Operators
# Logical Operators in python is used to combine multiple conditions and working with boolean values

# 1. And Opearator
# 2. Or Operator
# 3. Not Opearator


# 1. And Opearator
good_credit = True
high_income = True

if good_credit and high_income: # If both condition are true then run 
    print("Both condition are True")


# 2. OR Opearator
no_income = True
low_income = False

if no_income or low_income:  # If any one condtion is okie so run 
    print("Or condition Executed")


# 3. Not Opearator
# reverse the thing True to False  and False to True

n = False
if not n:
    print("True")
else:
    print("False")
    