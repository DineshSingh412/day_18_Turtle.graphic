print("welcome to rollercoaster! ")
height = int(input("What is your height in cm? "))
bill = 0
if height >=120:
    print("You can ride rollercoaster ")
    age = int(input("What is your age? "))
    if age <12:
        bill = 5
        print("child ticket is $5.")
    elif age<=18:
        bill = 7
        print("youth ticket is $7.")
    else:
        bill = 12
        print("adult ticket is $12")
    wants_a_photo = input("do you want to take a photo? Y or N.")
    if wants_a_photo == "Y":
        bill +=3

    print(f"your final bill is ${bill}")
else:
    print("You have to grow taller before you can ride.")
