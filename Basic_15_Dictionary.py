# This is built in datatype in python like  string,int (primitive datatype) ,  but this is collection datatypes like list or tuple
# Dictionary is a  collection datatype in python that store data in key-value pairs
# key is unique 
# value is any datatype
# Ordered
# Mutuable (add,change or remove items)

# name : waleed           name is key and waleed is a value

# Dictionary contains buncch of key-value pairs ( key is unique and value (any type or duplicate no matter))
waleed_dict = {
    "Name" : "Waleed Ahmed",
    "Marks" : 1100,
    "Marks" : 1300,    # Replace marks key in 2 time so python dont give error so it replaces marks value to the lastest one (1100 to 1300)
    "Class" : [12,45,67] # store value as a list datatype(so any datatype is possible so similarly list is a collection datatype so its okie)
}


# Accesing dictionary values using key

print(waleed_dict["Marks"])

print(waleed_dict["Class"][0]) # Accessing list value using key and index

print(waleed_dict.get("marks")) #  access value using key in get method (get method not give error when no key is found and simply return none)

# Setting Default value
print(waleed_dict.get("marks","Waleed Don")) # (key,defaultvalue) This will give default value after ,comma so if no key is present so show this default value

print(waleed_dict.get("Class"))


# Update Dictionary Value
dict2 = {
    "Name" : "Waleed Ahmed",
    "Marks" : [12,45,34,23,23,43],   # Storing list as a value
    "Section" : 1,
    "Pass" : True,
    "Tuple" : (12,56,"Waleed"),   # Storing tuple as a value
    "Fees" : [12,34,56]
}

dict2["Marks"] = "wALEED aHMED" # Update value from marks list to string  waleed ahmed

# dict2["Tuple"][0] = 1000  you can't update value in tuple

dict2["Fees"][1] = 1000 # Update fees list value in dictionary

# Add new key value
dict2["newkey"] = "New vALUE"

print(dict2["Marks"])
print(dict2["Tuple"])
print(dict2["Fees"])
print(dict2["newkey"])



# Iterate dictionary using loop 
dict_loop = {
    "Name" : "Waleed Ahmed",
    "Age" : 1000,
    1000 : 12
}

for i in dict_loop: # Iterate dictionary and get key from one by one 
    print(dict_loop[i]) # and using this key in i to print value 


# Dictionary inside dictionary (inner dictionary)

dic = {
    "Name":"Waleed Ahmed",
    "dict3" : {
        "Class" : "Nursery" # store nay type of data so dictionary store (and values access easily like list values acess in dictionary)
    }
}
print(dic["Name"]) # acess simple name

print(dic["dict3"]) # acess inside  dictionary (normal becasue you store any data type so just stored dictionary and acess values )

print(dic["dict3"]["Class"]) # simple acess inisde dictionary values