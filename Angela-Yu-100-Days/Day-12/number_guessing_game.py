import random
from log import logo
print(logo)
print('welcome to number Guessing Game!')
print("I'm thinking of a number between 1 to 100")
game_level = input("Choose difficulty. Type 'easy' or 'hard':")
computer_choice = random.randint(1,100)
def play_game(attempts):
    game_is_on = True
    while game_is_on:
        print(f"You have {attempts} attempts remaining to guess the number")
        attempts-=1
        guess = int(input("a make guess:"))
        if guess > computer_choice:
            print("Too high")
        elif guess<computer_choice:
            print("Too low")
        if guess != computer_choice and attempts > 0:
            print("guess again")
        elif attempts == 0 and guess != computer_choice:
            print("You've run out of guesses,you loss")
            game_is_on = False
        else:
            print(f"you got it! The answer was: {computer_choice}")
            game_is_on = False
if game_level == 'easy':
    attempts = 10
    play_game(attempts)
else:
    attempts = 5
    play_game(attempts)
