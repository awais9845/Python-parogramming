# intermediate level
# practice_1 

# std_name = input("Enter your name: ")
# obt_marks = []
# total_marks = 300

# for i in range(1,4):
#     marks = int(input(f"Enter marks of subject{i}: "))
#     obt_marks.append(marks)

#     if i <= 50:
#         print(f"subject{i} is passed")
#     else:
#         print(f"Subject{1} is failed")

# sum_marks = sum(obt_marks)

# avg = sum_marks / 3

# if avg >= 50:
#     print(f"\n{std_name} is passed")
# else:
#     print(f"{std_name} is pailed")

# std_record = {}

# std_record.update(
#     {
#     "name": std_name,
#     "sum": sum_marks,
#     "avg": avg
#      }
#     )

# # print(std_record)

# print("student_name: ", std_record["name"])
# print("sumOfMarks: ", std_record["sum"])
# print("avg_marks: ", std_record["avg"])



# practice_2 begginer level 

# products = ["mango", "banana", "onion", "tomato", "melon"]
# prices = [79.5, 45.0, 43.8,34.0,76.7]

# cust_Ord = input("Enter the product name: ")

# for i, product in enumerate(products):
#     if cust_Ord.lower() == product:
#         quantity = int(input("Enter the quantity: "))
#         total = quantity * prices[i]
#         print("\nProduct:", cust_Ord)
#         print("Price:", prices[i])
#         print("Quantity:", quantity)
#         print("Total:", total)

# if total >= 500:
#     discount_price = total * 50 / 100
#     print("with discount: ",discount_price)
# else:
#     print("without discount: ",total)


# practice_3 begginer level


# user = {
#     "username" : "awais khan",
#     "password" : "1234"
# }

# for i in range(1,4):
#     enter_username = input("Enter username: ")
#     enter_password = input("Enter password: ")
#     if enter_username == user["username"] and enter_password == user["password"]:
#         print("Loged in successful")
#         break
#     else:
#         print("Try again... ") 
# else:
#     print("Invalid credentials! all attempts are finished.")

# practice_01 begginer level 


students = []
students_marks =[]


for i in range(1,4):
    std_name = input(f"Enter student {i} name: ")
    std_age = int(input(f"Enter student {i} age: "))

    marks = []

    for j in range(1,4):
        std_marks = int(input(f"Enter subject{j} marks: "))
        marks.append(std_marks)
        
    result = sum(marks)
    record = {
        "std_name": std_name,
        "std_age" : std_age,
        "std_marks": result,
    }
    students.append(record.copy())
    students_marks.append(marks.copy())


print(students)
print(students_marks)
