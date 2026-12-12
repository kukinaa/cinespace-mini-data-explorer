import json

with open("data/cinema.json", "r") as file:
    data = json.load(file)
    print(data["cinema_name"])
    print(data["location"])

    print(data["booking_data"]["customer_name"])
    print(data["booking_data"]["movie_title"])
    print(data["booking_data"]["ticket_quantity"])
# ini kalo nested gittu yg ada di dalam yaaa, jadi lebih masuk ke datanya
    print(f'-'*20)
    print(data["movie_list"])
    print(data["movie_list"][0])
    print(data["movie_list"][2])
    print(f'-'*20)
    print(data["movie_list"][0:3])
    print(data["movie_list"][6:9])
    print(f'-'*20)
    print(data["movie_genres"].count("Animation"))
    print(f'-'*20)
    print(data["movie_list"]*2)
    print(f'-'*20)
    print(data["afternoon_movies"] + data["night_movies"])
    print(f'-'*20)
    print(data["movie_list"] in ["Joker"]) #posisi tertukar!
    
    print("Joker" in data["movie_list"])
    print("Titanic" not in data["movie_list"])
    print(f'-'*20)
    print(len(data["studio_data"]))
    print(data["studio_data"]["studio_2"]["capacity"], "-data kapasitas studio 2")
    print(f'-'*20)

    data["studio_data"]["studio_4"] = {
        "name": "Studio 4",
        "capacity": 120,
        "type": "IMAX"
    }
    print(data["studio_data"]["studio_4"])
    
    data["studio_data"]["studio_5"] = {
        "name": "Studio 5",
        "capacity": 120,
        "type": "IMAX"
    }
    print(data["studio_data"]["studio_5"])

    data["studio_data"]["studio_2"]["capacity"] = 90
    print("Studio 2 new capacity: ", data["studio_data"]["studio_2"]["capacity"])

    with open("data/cinema.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print(data["studio_data"]["studio_2"]["capacity"])

    # menghapus data
    # del data["studio_data"]["studio_5"]
    with open("data/cinema.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


    print(f'='*30)
    print('BOOKING MANAGEMENT AND SUMMARY')
    print(f'='*30)

    print("Customer Name: ", data["booking_data"]["customer_name"])
    print("Movie Title: ", data["booking_data"]["movie_title"])
    print("Ticket Type: ", data["booking_data"]["ticket_type"])
    print("Ticket Quantity: ", data["booking_data"]["ticket_quantity"])
    print(f'-'*30)
    print("Ticket Price: ", data["booking_data"]["ticket_price"])
    print("Calculate Total Payment")
    total_payment = data["booking_data"]["ticket_quantity"] * data["booking_data"]["ticket_price"]
    print(total_payment)
    print("Payment Status: ", data["booking_data"]["is_paid"])
    print(f'#'*30)

    print(f'='*30)
    print("CINESPACE OVERVIEW")
    print(f'-'*30)
    print("Cinema Name: ", data["cinema_name"])
    print("Location: ", data["location"])
    print(" ")
    print("Total Movies: ", len(data["movie_list"]))
    print("Total Studios: ", len(data["studio_data"]))
    print("Animation Movies: ", data["movie_genres"].count("Animation"))
    print("Joker Availble: ", "Joker" in data["movie_list"])
    print("Titanic Not Avaible: ", "Titanic" not in data["movie_list"])
    print(f'='*30)
