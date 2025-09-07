# while True:
#     text = input("Enter Text : ")

#     if text.lower() == "exit":
#         break

#     else:
#         emojis = {
#             ":)": "😊",
#             ":(": "☹️",
#             ":D": "😃",
#             ";)": "😉",
#             ":P": "😛",
#             ":O": "😮",
#             ":'(": "😢",
#             "XD": "😂",
#             "B)": "😎",
#             ":|": "😐",
#             ":/": "😕",
#             "<3": "❤️",
#             "</3": "💔",
#             ":*": "😘",
#             ":v": "😏"
#         }

#         for key,values in emojis.items():
#             text = text.replace(key,values)

#         print(text)

        

# # Youtube Tutorial Way

message = input("> ")
list_words = message.split(' ')

emojis = {
    ":)": "😊",
    ":(": "☹️",
    ":D": "😃",
    ";)": "😉",
    ":P": "😛",
    ":O": "😮",
    ":'(": "😢",
    "XD": "😂",
    "B)": "😎",
    ":|": "😐",
    ":/": "😕",
    "<3": "❤️",
    "</3": "💔",
    ":*": "😘",
    ":v": "😘" 
}


output = ""
for word in list_words: # iterate each word in list
    output += emojis.get(word,word) + " " # main logic : every word checks that in emojis so if word in emojis so get value and if not so 
# simply add this word to output string and give space b|w 

print(output) # Output store all string and simple if any word in dict so give value to this word all otherthings are same