from art import logo
print(logo)
# TODO 1: Write out the other 3 functions - subtract, multiply and divide.
def add(n1, n2):
    return n1 + n2

def sub(n1, n2):
    return n1 - n2

def mul(n1, n2):
    return n1 * n2

def div(n1, n2):
    return n1 / n2
# TODO 2: Add these 4 functions into a dictionary as the values. Keys = "+", "-", "*", "/"
operations ={
    "+": add,
    "-": sub,
    "*": mul,
    "/": div,
}
# TODO 3: Use the dictionary operations to perform the calculations. Multiply 4 * 8 using the dictionary.
# print(operations["*"](4,8))
def calculator():
    should_accumulate = True
    num1 = float(input("What is your first number?: "))

    while should_accumulate:
        for symbols in operations:
            print(symbols)
        operating_symbol = input("What is your operating symbol?: ")
        num2 = float(input("What is your second number?: "))
        answer = (operations[operating_symbol](num1,num2))
        print(f"{num1}{operating_symbol}{num2} = {answer}")

        choice = input(f"type 'y' to continue calculate the {answer} or type 'n' to start new calculation")
        if choice == "y":
            num1 = answer
        else:
            should_accumulate = False
            print("\n" * 20)
            calculator()

calculator()

# my_favourite_operator = add
# print(my_favourite_operator(2,3))


