# Methods

dict_1 ={
    "Name" : "Waleed Ahmed",
    "Class" : "Nusery",
    "Course" : "Artificial Intelligence"
}

# 1 .get()
print(dict_1.get("Name","No found")) # .get(key,default value) # simply giving value of this key and if this key is not present so simple none and if default value given so show


# 2 .keys()
print(dict_1.keys()) # Give all keys of dictionary


# 3 .values()
print(dict_1.values()) # give all values of dictionary 

# 4 .items()
print(dict_1.items())  # gives all items of dictionary key-values pairs


# 5 .Update  (easily add and update key values)
dict_1.update({"Course" : "English"}) # update course in english
print(dict_1)
dict_1.update({"NewKey" : "New Column"}) # Easily add new key value pair using update 
print(dict_1)


# 6 .pop  ( Remove any key-value pair using key)
dict_1.pop("NewKey") # Pop means remove any key vakue pair using key
print(dict_1) 

# 7 .popitem
dict_1.popitem() # remove the last inserted key-value pair
print(dict_1)


# 8 .copy
dict_copy = dict_1.copy() # make a shallow copy of dictionary
print(dict_copy)
print(dict_copy["Name"]) # acess value using key in new copy of dictionary


# 9 .clear()
print(dict_1.clear()) # remove all keys and values and empty dictionary



# Differnet and specIAL Method
# 10 .fromkeys (make a dictionary using key,values in list,tuples,setof keys)

keys = [12,34,56,45]
new_dict = dict.fromkeys(keys,1) # (keys,values) # assign all values to 1 and use keys as a list that makes  a proper dictionary
print(new_dict)

key1 = ["Name","Class","Section"]
valu = ["Waleed Ahmed",15,"A"]
new_dict2 = dict.fromkeys(key1,valu) # simple make a dictionary and set value to every key with this list
print(new_dict2)


new_dict3 = dict.fromkeys(keys) # simple create dictionary in keys and set all values to none
print(new_dict3)