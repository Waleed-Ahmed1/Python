# Unspacing means splitting the values of collections (like list or tuple) in to separate variable 
# storing list or tuples values in to differnet or more than one varibale

tup1 = (12,34,45)

x,y,z = tup1 # splitting tup1 items in differnt variable

print(x) # Conatins 12
print(y) # contains 34
print(z) # contains 45


list1 = [12,56,23,21]

w,a,l,e = list1 # splitting list1 items in differnt variable

print(w) # Conatins 12
print(a) # contains 56
print(l) # contains 23
print(e) # contains 21



print("Remaining")
# some items split and remaining split using (*)
remaining = [12,34,56,1,23,56,78]

q , r , *remain,z = remaining # this * means all remaining list are atored in this and splititng is completed

print(q) # contains 12 
print(r) # contains 34
print(remain) # contains all other remaining list


# if remaining values is not needed (dont care)
remaining2 = [12,34,56,1,23,56,78]

v,b,*_ = remaining2 # simply tell v,b stores 12 and 13 and _ this stores all other values(means dont need)
print(_)
