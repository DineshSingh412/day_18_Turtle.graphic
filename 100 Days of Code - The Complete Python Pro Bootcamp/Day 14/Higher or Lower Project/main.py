from game_data import data
import random
from art import logo, vs


def format_data(account):
    """Take the account data and return the printable format"""
    account_name = account["name"]
    account_descr = account["description"]
    account_country = account["country"]
    return f"{account_name}, a {account_descr}, from {account_country}"


def check_answer(user_guess, a_follower, b_follower):
    """Take a user guess and follower count and return if they get right."""
    if a_follower > b_follower:
        return user_guess == "a"
    else:
        return user_guess == "b"

print(logo)
score = 0
game_should_continue = True
account_b = random.choice(data)
while game_should_continue:
    # generate a random account from the game data
    account_a = account_b
    account_b = random.choice(data)

    if account_a == account_b:
        account_a = random.choice(data)

    print(f"Compare A: {format_data(account_a)} ")
    print(vs)
    print(f"Compare B: {format_data(account_b)} ")



    # format the account data input into printable format


    # Ask user for a guess
    guess = input("Who has more followers? Type 'A' or 'B'").lower()

    print("\n"*20)
    print(logo)
    # get follower count of each account
    a_follower_count = account_a["follower_count"]
    b_follower_count = account_b["follower_count"]

    # use if statement to check if user is correct
    is_correct = check_answer(guess, a_follower_count, b_follower_count)
    # give user feedback on their guess

    #Check if user is correct
    if is_correct:
        # score keeping

        score += 1
        print(f"You're right! Current score:{score} ")
    else:
        print(f"Sorry, that's wrong.Final score: {score} ")
        game_should_continue = False
    # make the game repeatable
    # making account as position B the next account at position A.