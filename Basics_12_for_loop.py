# For Loop is simply repeat a block of code for a specific number of time 
# it is mainly used to iterate sequences like lists , tuple , strings ,range

# in while loop simply repeat when the condition is true but in for loop you know how many time it repeated and mainly used to iterate things
# Use for when you know how many times use while when you dont.


# item is a variable that holds one character of string at a time (python is a sequqnce of string)
# this run and item hold one character like P and then again run and hold y and print all characters p y t h o n 
for item in "Python":
    print(item)

# Range is a python function(somtime list is long so use range to write range of numbers) that returns a sequence of number and works (start,stop,step) 
for item in range(1,5,1):# range(start stop step) print 1 to 4
    print(item)

# and if only give one number range(5) so show 0 to 4
for w in range(5):
    print(w)

# Iterate list elements (list can store any type of data(string,int,float.e.t.c,ordered,changeable,allow dupliactes))
# in list variable list can hold all items one by run and run and print 
for list in ["Waleed",23,23.0,False]:
    print(list)

# i can hold all data one by one and then run code one by one means print 1 and then hold 2 and print 2 -----
for i in [1,2,3,4,5,6]:
    print(i)

for i in range(10):
    print(i) # print 0 to 9


# Exercise

prices = [200,300,400,5000,10000,200]
sum = 0

for i in prices:
    sum += i # like sum = sum + i (take current value form sum and add i on it and again back to sum)
    # print(i)

print("The Total Sum is :",sum) 