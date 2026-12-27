import random

def game_guessing():
    lucky_num = random.randint(1, 60)
    while True:
        user_num = int(input("Guess the lucky number: "))
        if user_num == lucky_num:
            print("You won the game.")
            break
        elif user_num > lucky_num:
            print("It is too high")
        else:
            print("It is too low")
    print("Thank you for playing the game.")
game_guessing()
