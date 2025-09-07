# Convert Number value in to string (like 1 to one) using dictionary

num = {
    '1' : "One",
    '2' : "Two",
    '3' : "Three",
    '4' : "Four",
    '5' : "Five",
    '6' : "Six",
    '7' : "Seven",
    '8' : 'Eight',
    '9' : 'Nine',
    '0' : 'Zero'
}

phone = input("Enter Phone : ") # Takes a String

for i in phone: # Iterate string one by one character(means number)
    print(num[i],end=" ") # so show value and end=" " use to stay in this line and give one space and dont skip this line means row




# Youtube Method 

phones = input("Phone : ")

digital_mapping = {
    '1' : "One",
    '2' : "Two",
    '3' : "Three",
    '4' : "Four"
}

output = "" # Stores all iterations of loop in this 
for character in phones:
    output += digital_mapping.get(character,"!") + " " # store each number one by one and set defualt value if user enter other than 1,2,3,4

print(output)