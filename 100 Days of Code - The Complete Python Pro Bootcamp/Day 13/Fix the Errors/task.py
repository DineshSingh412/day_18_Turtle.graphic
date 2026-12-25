try:
    age = int(input("How old are you?"))
except ValueError:
    print("You have type an invalid number. Please try again in numerical number.")
    age = int(input("How old are you?"))
if age > 18:
    print(f"You can drive at age {age}.")
else:
    print(f"You can not drive at age {age}.")
