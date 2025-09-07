# String  Explain
# data type in python used to store text and alphabetic values and sentences . 

name = 'Hello sir' # single quote string

name1 = "Hello Bhai" # Double Quote String

name2 = '''Hello bhai sir''' # Triple Single Quote

h = "    hello     "

banana = " Apple Mango Banana Mango"

# Methods and Functions

# convert strint to capital letters(upper case)
print(name.upper())

# Convert string in to lower case
print(name.lower())

# capatalize use to capital first alphabet of first word of the line
print(name1.capitalize())

# find o in string and give the index no of first occurence (if o is not present so shows -1)
print(name.find('o'))

# Len Function use to check the overall length of the string
print(name.__len__())
print(len(name))

# Replace first word to second ( he to w)
print(name.replace('He','W'))

# strip use to remove white spaces 
print(h.strip()) # h with remove spaces  ( one other is left strip lstrip and one is rstrip right strip)
print(h) # Simple h with spaces 


# Split the string into substrings with separator(if no separator so separate white space)
s = "Ali , Ahmed , Waleed" # (split(separator))
print(s.split(',')) # like this ['Ali ', ' Ahmed ', ' Waleed']


# Join use (join to list words or substrings into single string)
j = ["Hello", "World", "Python"]
w = "".join(j) # Join all the upper list element in to single w string
print(w)


# starts with check the first word in all string if found so return true otherwise false
v = "Waleed is a good boy"
print(v.startswith('Waleed'))


# ends with check the end/last word in all string if found so return true otherwise false
j = "Ali is a good boy"
print(j.endswith('boy'))


# Count use to count this word/alphabet repeats in this string
count = "i want to count this two word in count and i again repeat count"
print(count.count('count'))


# Simple chcek which data of data is stored in string

# is alpha check the string has only alphabets and words (if any other such as space , number so return false)
print(count.isalpha())


a = "123"
print(a.isnumeric()) # is all integers/numerical values in string so return True

print(a.isdigit()) # is all digits in string so return True

print(a.isdecimal()) 

# Finding index in nay word in string
print(a.index('2'))

