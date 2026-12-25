from art import logo
print(logo)
# TODO-1: Ask the user for input
# TODO-2: Save data into dictionary {name: price}
# TODO-3: Whether if new bids need to be added
def find_highest_bidder(bidding_dictionary):
    winner = ""
    highest_bidder = 0

    for bidder in bidding_dictionary:
        bid_amount = bidding_dictionary[bidder]
        if bid_amount > highest_bidder:
            highest_bidder = bid_amount
            winner = bidder

    print(f"winner is {winner} with a bid of ${highest_bidder}")


bids = {}
continue_bidding = True
while continue_bidding:
    name = input("What is your name?: ")
    price = int(input("What's your Bid?: "))
    bids[name] = price
    should_continue = input("whether if new bidder need to be add, type 'yes' or 'no'.\n ").lower()
    if should_continue == "no":
        continue_bidding = False
        find_highest_bidder(bids)
    elif should_continue == "yes":
        print("\n" *20)

# TODO-4: Compare bids in dictionary

