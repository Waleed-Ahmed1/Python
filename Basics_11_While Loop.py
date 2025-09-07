# Loop is used to repeat a code for multiple times until a condtion is met


# While Loop (run code multiple time until codition is true if condition false so loop stop)

# while condition:
    # block of code that repeat until a condition is met
i=1
while i<=6:
    print(f"Waleed is {i}x time good")
    i+=1
print("Loop Stop")


password = ""
while password != "waleed":
    password = input("Enter Password : ")

print("Access Granted !")

# Making Patterns (simple print shapes using loops)
i = 1
while i <= 10:
    print("*" * i)
    i += 1


# Guess game
secret_pin = 9
guess_count = 0
guess_limit = 3

while guess_count < guess_limit:
    guess = int(input("Enter Secret Number : "))
    if guess == secret_pin:
        print("Guesss Correct")
        break
    guess_count += 1
    print("Wrong Attempt")
else: # Python allows to use else in while loop(run when condition false if use break to break then this not work)
    print("Guess Limit Ended")


