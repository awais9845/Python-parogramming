# Function 

# A function is a block of reusable code which perform specific task 

# syntax 

# def function_name():
    # code to execute

# function_name()

# def keyword used to define function 
# function_name  , this is a function name 
# () used for parameters 
# : show the beggining of the function 
# code to execute  which code we want to execute 


# def greet():
    # print("Nice to meet you ")

# greet()  # this is know as function calling 


# def add():
#     a = 3
#     b = 4
#     result = a + b
#     print(result)

# add()
# add()
# add()

# def student_details():
#     print("Name: Awais khan")
#     print("Department: Artificial Intelligence")
#     print("Semester: First")

# student_details()


# def university():
#     print("University: Abasyn university of Peshawar.")


# university()
# university()
# university()



# def std_info():
#     print("Std_name: Awais khan")
#     print("Std_age: 21")
#     print("Department: Artificial Intelligence")
#     print("Semester: First")

# std_info()


# parameters 
# these are variables written inside the parenthesis when we define a function

# def add(parameters):
    # code to execute

# add(value of the parameters)

# def add(a):
#     b = 3
#     result = a + b
#     print(result)
# add(3)

# def greet(name):
#     print("Hello", name)

# greet("Awais khan")

# # name is a parameter 
# # "Awais khan is a value"




# arguments 
# arguments are the actual value which we pass during the calling of the function


# def multiply(a,b):
#     print(a*b)

# multiply(3,5)


# a,b are the parameters
# 3,5 are the arguments which we pass during the calling of the function 


# multiple parameters and arguments 
# we can pass multiple parameters during defining the function 
# then we pass multiple arguments according to parameters 


# def std_info(name, age, department):
#     print(f"{name}  \n {age} \n {department}")


# std_info("awais khan", 21, "Artificial Intelligence")

# return statement 

# used to give result back to the function that we can store in a variable and can use it later

# def add(a,b):
#     return a + b

# result = add(3, 5)

# print(result) # 8


# def add(a,b):
#     a + b 

# result = add(2,4)

# print(result)  # None


# name = input("Enter your name: ")
# age = input("Enter your age: ")

# def std(name,age):
#     return name , age

# std_info = std(name, age)

# print(std_info)


# default arguments 

# default arguments are passed the value to the paramters if we don't pass the function use the default parameters

# def add(a =3 , b = 3):
#     print(a+b)

# add() # using default arugments 6

# add(4,5) # 9


# def greet(name = "awais"):
#     print(name)

# greet()  # awais
# greet("Waqas") #Waqas


# keyword arguments 
#  in this when we pass arguments we use the variables name and pass the values 

# def add(a,b):
    # print(a+b)

# add(a=3,b=5) # here a = 3 and b = 5 are keyword arguments we use variables names and pass the values to it 


# def std(name, roll_no):
    # print(name, roll_no)

# std(name="awais khan", roll_no=23) # here name = "awais khan" and roll_no = 23 are keyword arguments


# def order(product, price, quantity):
#     total = price * quantity
#     print("product: ", product)
#     print("Total: ", total)

# order(quantity=3, product="laptop", price=130)


# positional arguments 
# python function are used to pass the arguments to the parameter accordition to it's position or order 

# def student(name, age, department):
#     print("name: ", name)
#     print("age: ", age)
#     print("department: ", department)

# student("awais khan", 21, "AI")
# "awais khan" assign to name mean first value to first parameter
# 21 assign to age mean second value to second parameter
# "AI" assign to department mean third value to third parameter