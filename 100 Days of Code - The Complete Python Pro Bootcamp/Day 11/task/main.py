from art import logo
import random

def dealer_card():
    """Import card random from deck of cards"""
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 10]
    card = random.choice(cards)
    return card

def calculate_score(cards):
    """Take a list of cards and return the score calculated from the cards"""
    if sum(cards) == 21 and len(cards) == 2:
        return 0
    if 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)

    return sum(cards)

def compare(u_score, c_score):
    """take user score u_score  and computer score as c_score and compare them with each other"""
    if u_score == c_score:
        return "draw"
    elif u_score == 0:
        return "win, with black jack"
    elif c_score == 0:
        return "Lose, opponent has black jack"
    elif u_score > 21:
        return "you went over. you loose"
    elif c_score > 21:
        return "opponent went over. you win"
    elif u_score > c_score:
        return "You win"
    else:
        return "you lose"


def play_game():
    print(logo)
    user_cards = []
    computer_cards = []
    computer_score = -1
    user_score = -1
    is_game_over = False

    for _ in range(2):
        user_cards.append(dealer_card())
        computer_cards.append(dealer_card())

    while not is_game_over:
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)
        print(f"Your cards: {user_cards}, current score: {user_score}")
        print(f"Computer first card: {computer_cards[0]}")

        if user_score== 0 or  computer_score== 0 or user_score > 21:
            is_game_over = True
        else:
            user_should_deal =input("type 'y' to continue or type 'n' to pass ")
            if user_should_deal =="y":
                user_cards.append(dealer_card())
            else:
                is_game_over = True

    while computer_score != 0 and computer_score < 17:
        computer_cards.append(dealer_card())
        computer_score = calculate_score(computer_cards)

    print(f"Your final cards: {user_cards}, final score: {user_score}")
    print(f"Computer final card: {computer_cards}, final score: {computer_score}")
    print(compare(user_score, computer_score))

while input("Do you want to play black jack. type 'y' or 'n' " ) == "y":
    print("\n"* 20)
    play_game()

