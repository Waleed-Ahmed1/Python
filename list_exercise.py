# Find largest Number in the list

num = [1,2,3,45,56,1000,34]
max = num[0] # This stores first number to compare 
for i in num:
    if max < i: # check every number with respect to max first max is 1 and then check any number is gretaer so max change to greater and in end greater number save  
        max = i

print(f"The Greatest is {max}")



# aCCORDING TO YOUTUBE way
number = [12,34,23,12,2,45]
max = num[0]

for i in number:
    if i > max:
        max = i

print(f"The Greatest Number is {max}")