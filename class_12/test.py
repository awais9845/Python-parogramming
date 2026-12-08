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


# students = []
# students_marks =[]


# for i in range(1,4):
#     std_name = input(f"Enter student {i} name: ")
#     std_age = int(input(f"Enter student {i} age: "))

#     marks = []

#     for j in range(1,4):
#         std_marks = int(input(f"Enter subject{j} marks: "))
#         marks.append(std_marks)
        
#     result = sum(marks)
#     record = {
#         "std_name": std_name,
#         "std_age" : std_age,
#         "std_marks": marks,
#     }
#     students.append(record.copy())
#     students_marks.append(result)


# print(students[0]["std_marks"])
# # print(students_marks)


# prod = {
#     "products" : ["chips", "dew", "sting", "biscuits","tablet" ],
#     "prices": [5,120,70,30,150]
# }

# stocks ={
#     "stocks" : [4,3,2,6,9]
# }



# for i, j in zip(prod["products"], stocks["stocks"]) :
#     print(f"{i} : {j}")

# shopkeeper = input("Enter the product name to buy: ")

# for index, (i , j , price )in enumerate(zip(prod["products"], stocks["stocks"], prod["prices"])):
#     if i == shopkeeper:
#         print(f"stock available {j}")
#         req_stock = int(input("Enter the stock you need :"))
#         if req_stock <= j:
#             total_bill = req_stock * price
#             print("total bill : ", total_bill)
#             remaining_stock = j - req_stock
#             # print(f"remainig stock {remaining_stock}")
#             stocks["stocks"][index] = remaining_stock
#             # print(stocks["stocks"])

#             print("\n updated inventery")
#             for prod, stock in zip(prod["products"],stocks["stocks"]):
#                  print(f"{prod} : {stock}")
#         else:
#             print("insuggicienct stock! ")
#         break
   
# else:
#         print("item not found")
        


# intermediate_practice 6
# list_1 =[]
# word_frequency ={}

# para = input("Enter a paragraph: ")
# updated_para = para.lower()
# updated_para = updated_para.replace(".", "")
# split = updated_para.split(" ")
# list_1.extend(split)

# # print(updated_para)
# # print(split)
# # print(list_1)

# for word in set(list_1):
#     print(word, list_1.count(word))
#     word_frequency.update({f"{word}": list_1.count(word)})
#     # print(word_frequency)

# print(set(list_1))



# hard practice_01

# data = {
#     "products": ["chips", "biscuits", "dew", "sting", "cook"],
#     "prices" :[30, 40, 120, 70, 120]
# }

# cart = {
#     "items": [],
#     "quantity":[],
#     "prices": []
# }

# for items, prices in zip(data["products"], data["prices"]):
#     print(f"{items} : {prices}")

# for i in range(len(data["products"])):
#     order = input("Enter a product name : ")
#     if order == "done":
#         break
#     quantity = int(input("Enter quantity : "))
#     for items , prices in zip(data["products"], data["prices"]):
#         if items == order:
#             cart["items"].append(order)
#             cart["quantity"].append(quantity)
#             cart["prices"].append(prices)
#             print("Product added successfully.")
#             break

# subtotal = 0
# for quantity , price in zip(cart["quantity"],cart["prices"]):
#     subtotal += quantity * price

# print(f"{cart['items'] } : {cart['quantity']} : {cart['prices']}")
# print(subtotal)
# print(cart["items"])


# hard level exercise 08 

courses = {
    "subjects": ["english", "urdu", "isl", "physics", "pakStudy"],
    "seats": [30, 50,60,20,10]
}

reg_students ={
    "name": [],
    "reg_no": [],
    "course" : []
}


for subjects in courses["subjects"]:
    print(subjects)

std_Name = input("Enter your name: ")
reg_no = int(input("Enter registration no: "))
reg_students["name"].append(std_Name)
reg_students["reg_no"].append(reg_no)

for i in range(len(courses["subjects"])):
    select_Course = input("Select your Course: ")
    if select_Course == "done":
        break
    found = False
    for course , seats in zip(courses["subjects"], courses["seats"]):
            if select_Course == course:
                found = True
                if seats > 0:
                    if select_Course not in reg_students["course"]:
                        print("You have been added successfully to the course.")
                        index = courses["subjects"].index(course)
                        courses["seats"][index] -= 1
                        reg_students["course"].append(select_Course)
                    else:
                        print("You have already added to this course: ")
                else:
                    print("No seat is avialable.")
                break
    if found == False:
        print("Course not found: ")
        break
print(courses["subjects"])
print(f"\n student enroll in the following courses \n{reg_students}")