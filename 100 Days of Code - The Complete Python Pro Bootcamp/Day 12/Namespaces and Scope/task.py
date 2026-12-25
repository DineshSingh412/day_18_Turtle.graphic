enemies = 1


def increase_enemies():
    enemies = 2
    print(f"enemies inside function: {enemies}")


increase_enemies()
print(f"enemies outside function: {enemies}")

# local scope
def drink_potion():
    potion_strength = 2
    print(potion_strength)

# drink_potion()
# print(potion_strength)


# global scope
player_health = 10
def drink_potion():
    potion_strength = 2
    print(player_health)
# def my_function():
#     my_local_var = 2
#     print(my_local_var)
#
# my_global_var = 3
# def my_function():
#     print(my_global_var)