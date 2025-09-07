# Nested Loop means simple add loop inside the another loop
# one thing inside the another
# construct the inner loop inside the body of outer loop


# print list of corordinates means pairs like (x,y)
for x in range(0,6,1):                      # outer loop
    for y in range(0,6):                    # inner loop
        print(f"({x},{y})")


# Challenge of nested Loop (difficult) make a f shape with (x)
# using for loop
for i in [5,2,5,2,2]:
    print("X"*i)

# using nested loop(for loop)
for i in [5,2,5,2,2]:
    for y in "X":
        print(y*i)

# Challenge youtube method
numbers = [5,2,5,2,2]
for i in numbers:
    output = ''
    for x in range(i):
        output += 'x' # this loop run i number of time so suppose i is 5 so in after running this loop output = xxxxx and then out form this loop and run print statement(that is part of the outer lop and then go again in outer loop)
    print(output) 

# Printing Shapes (simple Wihtout Spacing)
for i in [5,3,1]:
    print("*"*i)