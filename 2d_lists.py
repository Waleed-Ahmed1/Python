# 1d arrays is just a 1 row
list_1d = [12,34,56,78]

# 2D
# Basically 2d is like rows and columns (like tables or grids)
# 2D list is just a list of lists
# contains rows and columns
# more than one rows
# like basically drawing 3x3 matrix

wal = [   # This is a 2d list in python that list inside the list
    [12,34,56],
    [12,3445,23],
    [1,34,23]
]
print(wal)


list2 = [
    [1,3,23],
    [12,34,56]
]
for i in list2: # This list is showing in row form in print statemnt that,s why i run using loop to get first and then second row and print in column form (no special thing)
    print(i)


# Accessing Item in 2d Array
acces_list = [
    [12,34,45,67],
    [23,45,67,89]
]
print(acces_list)

print(acces_list[1][2]) # (row,column) Simply accessing by giving row and column to access any elementt

print(acces_list[0]) # This will give complete row 

# Access Range of items (in 2d range of rows)
print(acces_list[0:2]) # acess two rows (0,1)

print(acces_list[0][0:2]) # acess one row and two elemts in this (row,column:column)


# Update item using index
acces_list[1][2] = 1000 # so this changes to 67 to 1000
print(acces_list)

acces_list[0] = [12,13] # Update row 1 and easily updated
print(acces_list)


# using nested loop to iterate each element
# print all elements
for i in acces_list: # this take 2 rows(means list)
    for x in i: # and then this takes one list that i has and print all elements and then go again to i and takes 2nd row and then come in x and x print all elements
        print(x)


# iterate and print all elements 
matrix = [
    [12,34,12],
    [12,32,32],
    [54,43,23]
]

for row in matrix: # take rows
    for item in row: # take rows and take it step by step like item
        print(item)