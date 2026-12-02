def bike_cost():
    distance=float(input("Enter the total distance: "))
    milage = float(input("Enter the milage of the bike: "))
    price = float(input("Enter the price of the petrol per litre: "))
    petrol_needed = distance / milage
    trip_cost = petrol_needed * price
    return_trip_cost = trip_cost *2
    print("Total petrol needed: ",petrol_needed)
    print("Total trip cost: ",trip_cost)
    print("Total return trip cost: ",return_trip_cost)

bike_cost()