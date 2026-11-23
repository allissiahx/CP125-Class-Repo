# Lab 01 Exercise 4: Dynamic Parking Rate
def get_hourly_rate(vehicle_type, hour):
    if vehicle_type == "Electric":
        price = 2.0
    elif vehicle_type == "Hybrid":
        if (hour >= 0 and hour <= 6) or (hour >= 22 and hour <=23):
            price = 2.0
        else:
            price = 5.0
    else:
        price = 5.0

    return print(price)

get_hourly_rate("Hybrid", 23)
get_hourly_rate("Hybrid", 13)
get_hourly_rate("Sedan",2)
