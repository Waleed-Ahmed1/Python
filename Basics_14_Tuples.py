# Tuple is a collection of items(like a list) but immutable and other all things same to list(ordered,all types of data,allow duplicates)
# Tuple is a structure like a list that has collection of mutiple items in a single variable
# but this is immutuable (can not add,change,modify or remove item)


# With Paranthesis
tuple2 = (23,45,23,"Hellp Guys")

# Without paranthesis (python can automatically make a tuple you should simple separate using comma)
tuple1 = 12,12,34,56,"Waleed Ahmed"

print(type(tuple1))
print(type(tuple2))



# Methods (only 2 methods (same as list) and tuple is immutable that why other method dont use in this)
# 1
count = tuple1.count(12) # Check num of occurence of item(how many time repeat in tuple)
print(count)

# 2
index = tuple1.index(34) # tell the index number pof this element
print(index)



# Accessing Tuple Item using index
print(tuple1[1])
# giving a range of items
print(tuple2[1:3])