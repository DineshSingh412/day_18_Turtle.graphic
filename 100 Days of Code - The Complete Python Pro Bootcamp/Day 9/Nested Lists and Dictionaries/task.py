capitals = {
    "france": "paris",
    "Germany": "Berlin",
}

# travel_log = {
#     "France": ["Paris","Lille","Dijon"],
#     "Germany": ["Stuttgart","Berlin"],
# }
#print(travel_log["France"])

nested_list = ["A", "B", ["C","D"]]
#print(nested_list[2][1])

travel_log = {
    "France": {
        "city_visit": ["Paris", "Berlin"],
        "total_visit": 5
    },
    "Germany": {
        "city_visit": ["Paris", "Berlin"],
        "total_visit": 5
    },
}

print(travel_log["Germany"]["city_visit"])