print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What was the total tip amount? 10 12 15 "))
person = int(input("How many people to split the bill? "))

tip_Percentage = tip / 100
total_tip = bill * tip_Percentage
total_bill = bill + total_tip
bill_per_person = total_bill / person
final_amount = round(bill_per_person, 2)
print(f"Each person should pay ${final_amount}")