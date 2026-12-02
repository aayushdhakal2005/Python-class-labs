def electricity_bill():
    units=float(input("Enter the elecricity units used: "))
    energy_cost =units*9.5
    total = energy_cost+30
    print("Total energy cost: ",energy_cost)
    print("Total cost with service charge: ",total)

electricity_bill()