# Note :  print("hello") people think that always write some text in print with doublw quotes so this is wrong you write any number 
# and anything but proper sequnence and format and + use in same data type and use separate datatype use  , and in advnace use f strings

name = "Waleed"
print("Your name is : " + name) # This + workd in this because both are sting your name is and name both are strings

marks = 234
# print("Your Marks is "+ marks) # This shows error because this + in between string and int so shows error ( your marks text is string and marks is int)

print(23+marks) # This properly works  because both are strings



print("Marks is  : ",marks) # This Comma properly works in this situation because string and int is different in this comma 


print(f"Marks is : {marks}") # use f-string in this so deal with string and use any variable this is easy and advanced way 

a = 23
print("Heloo : " , a)
print(f"hello {a}")