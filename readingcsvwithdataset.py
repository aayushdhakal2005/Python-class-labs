import csv 
with open("Student_performance.csv", "r", newline="") as file:
    reader = csv.reader(file)
    header = next(reader)

    print(header)

    pass_count = 0
    fail_count = 0


    # for row in reader:
    #     if row[12]=="Pass":
    #         pass_count +=1
    #     elif row[12]=="Fail":
    #         fail_count +=1

    # print("Total Pass: ", pass_count)
    # print("Total Fail: ", fail_count)

    # above_90 = 0
    # below_90 = 0

    # for row in reader:
    #     if row[11]>"90":
    #         above_90 +=1

    #     if row[11]<"90":
    #         below_90 +=1
    # print("Above 90: ", above_90)
    # print("Below 90: ", below_90)

    
    chitwan_count = 0
    for row in reader:
        if row[1]=="Chitwan":
            chitwan_count +=1
            
    print("People from Chitwan :",chitwan_count)

    file.seek(0)
    reader = csv.reader(file)
    header = next(reader)

    butwal_counts = 0
    for row in reader:
        if row[1]=="Butwal":
            butwal_counts +=1
    print("People from Butwal: ",butwal_counts)



