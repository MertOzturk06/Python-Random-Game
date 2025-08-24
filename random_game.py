import time
import random



numbers_list = []

for i in range(1,101):
    numbers_list.append(i)


def random_game(number):
    time.sleep(1)
    python=random.sample(numbers_list,k=1)[0]
    
    print(f"You entered {number} , Python entered {python}")
    time.sleep(0.75)

    if number and python:
        if number == python:
            print("It's SAME numbers")

        elif number < python:
            print("Python's number is bigger than yours")  

        elif number > python:
            print("Your Number is bigger than Python")     


    print("-----------------------------")
    print("-----------------------------") 
    time.sleep(2.1) 


    while True:
        take_again_answer=input("To continue the game press '1' , To exit the game press '*'   ")  

        if take_again_answer == '1':
            print("We'll continue the game...")
            time.sleep(2)
            starting()
            break   
        
        elif take_again_answer == '*':
            print("Existing the game......")
            time.sleep(3)
            print("Thank you so much to play my random game 🥰")
            break



def starting():
    print("WELCOME....")
    time.sleep(1.32)
    print("To exit the game, press '*' ")
    time.sleep(1.32)

    while True :
        get_user_number=input("Lütfen bir sayı giriniz :   ")

        if get_user_number == '*':
            print("Existing the game......")
            time.sleep(3)
            print("Thank you so much to play my random game 🥰")
            break

        if get_user_number == "":
            print("Please enter a NUMBER  between 1 and 100")
            time.sleep(1.15)
            continue

        if int(get_user_number) in numbers_list :
            take_user_number = int(get_user_number)
            random_game(take_user_number)
            break





starting()