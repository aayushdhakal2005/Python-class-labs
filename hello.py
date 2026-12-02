# import sys
# sys.stdout.reconfigure(encoding='utf-8')


# # Writing a Nepali text file
# with open("nepali.txt", "w", encoding="utf-8") as file:
#     file.write("नमस्ते Nepal\n")

# # Reading using UTF-8
# with open("nepali.txt", "r", encoding="utf-8") as file:
#     print(file.read())

# # Trying Latin-1 encoding
# try:
#     with open("nepali.txt", "r", encoding="latin-1") as file:
#         print(file.read())
# except UnicodeDecodeError as e:
#     print("UnicodeDecodeError:", e)

# # Trying CP1252 encoding
# try:
#     with open("nepali.txt", "r", encoding="cp1252") as file:
#         print(file.read())
# except UnicodeDecodeError as e:
#     print("UnicodeDecodeError:", e)



# with open("notes.txt","r") as f:
#     print(f.read(6))
#     print(f.tell())
#     f.seek(8)
#     print(f.readline().strip())



# import csv
# import os

# def register_form():
#     name = input("Enter your full name: ")
#     email = input("Enter your email: ")
#     username = input("Create username: ")
#     gender = input("Enter your gender: ")
#     phone = input("Enter your phone number: ")

#     with open("registrations.csv", "a", newline="") as file:
#         writer = csv.writer(file)
#         writer.writerow([name, email, username, gender, phone])

#     print("\nRegistration successful!")


# def count_registered():
#     if not os.path.exists("registrations.csv"):
#         print("Total registered users: 0")
#         return

#     with open("registrations.csv", "r", newline="") as file:
#         reader = csv.reader(file)
#         total = sum(1 for row in reader)

#     print("Total registered users:", total)


# # Main program
# while True:
#     print("\n===== REGISTRATION FORM =====")
#     print("1. Register")
#     print("2. Show total registrations")
#     print("3. Exit")

#     choice = input("Enter your choice: ")

#     if choice == "1":
#         register_form()
#     elif choice == "2":
#         count_registered()
#     elif choice == "3":
#         print("Program closed.")
#         break
#     else:
#         print("Invalid choice!")


# csv file write

# import csv
# with open("marks.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["name", "python", "stats"])
#     writer.writerow(["Shanti", 78, 65])
#     writer.writerows([["Yunisha", 88, 91],
#                     ["Sanjal", 45, 38]])


# # csv file read
# # import csv
# with open("marks.csv", "r", newline="") as file:
#     reader = csv.reader(file)
#     header = next(reader)
#     header1 = next(reader)
#     print(header)
#     print(header1)
#     for row in reader:
#         print(row)


# Dict writer
# import csv
# students = [{"name":"Ridhima","python":81,"stats":77},
#             {"name":"Kritika","python":69,"stats":72}]
# with open("new_marks.csv", "w", newline="") as file:
#     writer = csv.DictWriter(file, fieldnames=["name", "python", "stats"])
#     writer.writeheader()
#     writer.writerows(students)

# # Dict reader
# total_python = 0
# count = 0
# with open("new_marks.csv", "r", newline="") as file:
#     for row in csv.DictReader(file):
#         total = int(row["python"]) + int(row["stats"])
#         print(row["name"], "total =",total)
#         total_python +=int(row["python"])
#         count +=1
#         print("Average Python marks:", round(total_python / count, 2))

# json write
# import json 
# student ={
#     "name": "Shanti",
#     "age": 21,
#     "subjects": ["Python","Statistics"],
#     "passed": True,
# }
# with open("student.json","w")as file:
#     json.dump(student, file indent=4)


# # json read
# with open("student.json", "r") as file:
# student=json






# updatoing jso n file

# with open("student.json","r") as file:
#     student = json.load(file)

#     student["age"] =22
#     student["subjects"].append("Data Mining")
#     with open("student.json", "w")as ile:
#         json.dump(student, file, indent=4)



# multiple execption 

# try:
#     a = int(input("a: "))
#     b = int(input("b: "))
#     print(a / b)
# except ValueError:
#     print(Numbers only)
# except ZeroDivisionError as e:
#     print("Error:", e)






# inflation and gdp

#  Write future_price(price, rate, years) that uses a loop to apply inflation every year. 
# Find the price of a Rs 150 momo plate after 5 years at 6.5% inflation. 
# 2. Write a recursive version future_price_rec(price, rate, years) and show it gives the same answer. (Base case: years == 0.) 
# 3. Write growth_rate(old, new) that returns the percentage change, and use it on the data below. Real growth = GDP growth − inflation.

# def future_price(price, rate, years):
#     for i in range(years):
#         price = price + (price * rate / 100)

#     return price


# result = future_price(150, 6.5, 5)

# print("Future price of momo:", round(result, 2))

# def Simple_Interest():
#     principle = float(input("Enter the price:"))
#     interest = float(input("Enter the interest rate:"))
#     year = float(input("Enter the year:"))

#     SI = (principle*interest*year)/100
#     total = principle + interest
#     return SI, total

# result = Simple_Interest()
# print(result)

# def Data_Pack():
#     pack = int(input("Enter data pack size(MB): "))
#     daily =int(input("Enter daily data usage(MB):"))
#     days = pack // daily
#     left = pack % daily
#     gb = pack / 1024

#     print("The pack lasts", days, "full days")
#     print("Data left", left, "MB")
#     print("The size in GB:", gb)
#     print("The size in GB:", round(gb,2))
# result=Data_Pack()
# print(result)




def land_area():
    length = float(input("Enter length (feet): "))
    breadth = float(input("Enter breadth (feet): "))
    area = length * breadth
    ropani = int(area // 5476)
    remaining = area % 5476
    aana = int(remaining // 342.25)
    sq_ft = remaining % 342.25
    print("Total land area:")
    print(ropani, "Ropani", aana, "Aana", round(sq_ft, 2), "Sq. Ft.")

land_area()

     
    



