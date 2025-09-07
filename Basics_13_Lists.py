# List is basically a collection used to store multiple items in a single variable 
# 1. Store any data type items/values (int,float ,str ,e.t.c)
# 2. Ordered
# 3.Changebale (update,add or delete any value)
# 4. Allow Duplicates

# this is list that store mutiple items/values in a single variable
name_list = ["Waleed","Ali Ahmed","Hassan Ahmed","Shayan Ahmed","Taleeb"]

marks_list = [12,34,56,23,12]
print(marks_list)

mix_list = ["Waleed",97,97.96,True] # List contains Multiple items of differnet datatypes
print(type(mix_list))


# Accessing Items using index                       (like in string accessing character in string usign index)lis
lis = [12,"Waleed",45,True]

print(lis[0]) # print 1st element 12

print(lis[3]) # print 4th element index(3) boolean value True 

print(lis[-1]) # print last element -1 to onward -n means end to start

print(lis[-2]) # Print Second Last Element


# Selecting a range of items (multiple items)
print(lis[2:4]) # means index 2 to 3 because last always not including ourself

print(lis[1:]) # index 1 to last

print(lis[:3]) #index 0 to 2

print(lis[:]) # start to last full


# Updating item values using index
update_lis = [12,34,"Waleed ahmed"]
print(update_lis) # Defore Updating Value

update_lis[0] = 10000 # value 12 change to 10000

print(update_lis) # After Updating Value

update_lis[2] = "Ali Ahmed" # Update waleed ahmed to ali ahmed

print(update_lis)