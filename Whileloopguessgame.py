secret_num = ""

while secret_num != 13:
    secret_num = int(input("Enter Number : "))

print("Done")


secret_num = 9
user = ""
attempts = 0

while user != secret_num:
    user = int(input("Enter Your Pin : "))
    attempts += 1
    if attempts >= 3:
        print("Incorrect Password")
        break

print("Done")


# Proffesional Way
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