# Modifying Global Scope

enemies = 1


def increase_enemies(enemy):

    return enemy + 1
    print(f"enemies inside function: {enemies}")


enemies = increase_enemies(enemies)
print(f"enemies outside function: {enemies}")



a = 1
def my_fun():
    global a
    a += 1
    print(a)


