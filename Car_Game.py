# Do it in my own style and logic
import time

while True:
    command = input("< ").lower()
    if command == "help":
        print("Start - to start the car")
        print("Stop - to stop the car")
        print("quit - to quit")
    elif command == "start":
        print("Wait -- Starting ...")
        time.sleep(2)
        print("Your Car is Started")
    elif command == "stop":
        print("Your Car is Stopped !")
    elif command == "quit":
        print("Okie Exitted")
        break
    else:
        print("I dont Understand that !")
    
# Do this with youtube tutorial logic

comm = ""

while comm != "quit": # this condition is already in elif statment so simple way is to simply true this and then want to break so using break

    comm = input("> ").lower()
    if comm == "start":
        print("Your Car is Started.")
    elif comm == "stop":
        print("Car Stopped !")
    elif comm == "help":
        print('''
        Start - to start the car
        Stop - to stop the car
        quit - to quit the car
        ''')
    elif comm == "quit":
        print("Okie Quitted !")
        break
    else:
        print("I dont understand that !")


# Going this code in advanced way to check already started and stoped 
# Advanced Version of the code 

comm = ""
start = False
stop = False

while True:

    comm = input("< ").lower()

    if comm == "start":
        if start == False:
            print("Your Car is Started !")
            start = True
            stop = False
        elif start == True:
            print("Your Car is already Started !")

    elif comm == "stop":
        if stop == False:
            print("Your Car is Stopped !")
            stop = True
            start = False
        elif stop == True:
            print("Your Car is already Stopped !")

    elif comm == "help":
        print('''
        Start - to start the car
        Stop - to stop the car
        quit - to quit the car
        ''')
    elif comm == "quit":
        print("Okie Quitted !")
        break
    else:
        print("I dont understand that !")

    