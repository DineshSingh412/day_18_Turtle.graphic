from art import logo
from random import randint


EASY_LEVEL_TURN = 10
HARD_LEVEL_TURN = 5

# to check answer
def check_answer(user_guess, actual_answer, turns):
    """Checks answer against guess, returns the number of turns remaining."""
    if user_guess > actual_answer:
        print("Too high.")
        return turns - 1
    elif user_guess < actual_answer:
        print("Too low.")
        return turns - 1
    else:
        print(f"Congrats! You got it! The answer is {actual_answer}")
# set difficulty
def difficulty_level():
    level = input("Choose a difficulty: type 'easy' for easy and 'hard' for easy difficulty:  ")
    if level == "easy":
        return EASY_LEVEL_TURN
    else:
        return HARD_LEVEL_TURN

def game():
    print(logo)
    # Choosing a random number between 1 and 100.
    print("Welcome to the Number Guessing Project")
    print("I am thinking of a number between 1 and 100.")
    answer = randint(1, 100)
    print(f"pssst, the correct answer is: {answer}")

    turns = difficulty_level()

# Repeat the guessing functionality if they get it wrong.
    guess = 0
    while guess != answer:
        print(f"You have {turns} turns remaining.")
        guess = int(input("Make a Guess: "))
        turns = check_answer(guess, answer, turns)

        if turns == 0:
            print("you have run out of turns")
            return
        elif guess != answer:
            print("Guess again")



game()