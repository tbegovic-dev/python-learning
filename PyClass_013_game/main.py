#lets make a simple number guessing game.
#it will generate a number from 0-100 and then ask the user to chose number or selct x to terminate
#the game will ask the user to enter a number and then if the number is too large or small, or have 
# selected earlier and if the user input the right number, and print number of attempts and users score
#(score_max = 100) and with every wrong attempt: (score_max -= 5)
import random
import os

def cls():
    os.system("clear")


def game(attempts, range_max):
    while True:
        if range_max == 0:
            print("Game Over (range depleated)")
            attempts += 1
            print(f"Attempts: {attempts}")
            break
            cls()
        else:
            range_random = random.randint(1,range_max)
            print(f"RANGE(1-{range_max})")
            print("terminate='x'")
            select = input("Guess the number: ")
        
        if select == range_random:
            print("Guessed correctly")
            attempts += 1
            print(f"Attempts: {attempts}")
            break
        if select == "x" or select == "X":
            break
        if select != range_random:
            print("Wrong, try again")
            range_max -= 5
            attempts += 1
            cls()

def game2():
    pass


def main():
    range_max = 100
    attempts = 0
    game(attempts, range_max)
    game2()
    
    
    
    
    

if __name__ == "__main__":
    main()