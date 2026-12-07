import json

with open("data/cinema.json", "r") as file:
    data = json.load(file)
    print(data["cinema_name"])
    print(data["location"])

    print(data["booking_data"]["customer_name"])
    print(data["booking_data"]["movie_title"])
    print(data["booking_data"]["ticket_quantity"])
# ini kalo nested gittu yg ada didalam yaaa, jadi lebih masuk ke datanya
    print(f'-'*20)
    print(data["movie_list"])
    print(data["movie_list"][0])
    print(data["movie_list"][2])
    print(f'-'*20)
    print(data["movie_list"][0:3])
    print(data["movie_list"][6:9])