# List Meth0d(attached on object use (.) to call) or functions( something you define it self or built in (not belong to object) ) 
#  operations that are performed in a list

list1 = [12,34,56,34,23,12]


# Methods
list1.append(12) # append means add new item in list in end
list1.append("Append")
print(list1)

list1.insert(1,'Insert') # (index,value) Add new item in the list but at the certain position
print(list1)

# [12, 'Insert', 34, 56, 34, 23, 12, 12, 'Append'] check output

list1.remove(list1[0]) # Removing item using list index
list1.remove(34) # Removing item using item value
print(list1)


list1.reverse() # This will reverse the all items in the list
print(list1)


count = list1.count(12) # Count the occurence of this value
print(count)


index = list1.index("Append") # Easily chceck the index of any value of first occurence
print(index) 


list1.pop() # By default it removes last element of the list 
list1.pop(0) # Remove the elment using index 
print(list1)


# Check any value in list using in 
print(50 in list1) # True of False


list1.sort() # This will sort your list with ascending order
print(list1)
list1.sort(reverse=True) # Sort this list in descending order
print(list1)


list2 = list1.copy() # This will create a copy of this list and list 2 is another list so i chnage anyhting in this so cant affect the other
list2.append("Hello Guys")
print(list1)   # These Two lists are independent lists
print(list2)  # Hello guys value is added only in list2


list1.clear() # This will delete all items and clear the list
print(list1)


# Functions
sum = sum(list1)
print(sum)






# Exercise to remove duplicates of a list
# youtube Method 

waleed_list = [12,45,12,45,14,23,56]
unique = []

for number in waleed_list: # Iterate each number
    if number  not in unique: # Check num is not in unique list so add usig apppend so no duplicate is alllowed this is the logic 
        unique.append(number)

print(waleed_list)
print(unique)

