# Two Types of type casting 
#1... iMPLICIT Type Casting (do python own)
s =23
h =56.0
print(23+56.0) # Python simply solve this and convert float type in to int 


#2... Explicit Type Casting
# User do own means convert one datatype to another


# Type Conversion
# name = "Hello Waleed"

# name1 = int(name)


nam = 225

print(type(str(nam))) # Convert nam integer into string


name = "Waleed"
name2 = "Ali"

print(name+str(nam)) # Check Convert Type nam int in to string


# a = "Hello" 
# b = int(a)  # When converting string to int so it shows error becauase this string has characters if string has numbers then you convert successfullt
# print(type(b))


h = "12"
g = int(h) # Succesfully converted string to integer because this string has numbers
print(type(g))

f = 23.0
vf = int(f) # Check float easily  converted in to  integer
print(type(vf)) 

# so you easily convert data type using int str float bool functions

wal = True
ks = int(wal)
ka =str(wal)
print(type(ka)) # simple concert bool into  string and int


