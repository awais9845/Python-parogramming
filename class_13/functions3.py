# scope of vaiables 

# mean a variable is accessible in which places 

# it has further four types 
# 1. local scope
# 2. global scope 
# 3. enclosing scope 
# 4. built-in scope


# local scope 
# a varialbe created inside a function and will be accessible only inside that function 


# def std():
#     name = "Awais khan"
#     print(name)

# std()

# def std(name):
#     name = name
#     print(name)


# std("Awais khan")
# print(name) # it gives error because it is not accessible out side the function 


# def add():
#     a = 4
#     b = 5
#     result = a + b
#     print(result)

# add()

# print(result) # this also give error because it is local variable it is not defined outside the function 


# global scope of variable 

# a variable declared outside the function and it is accesbile everywhere in the file 


# name = "Awais khan"


# def std():
#     print(name)


# std()
# print(name)

# a = 4 
# b =8 

# def multiply():
#     return a + b 

# result = multiply()
# print(result)

# in the above example a and b have global scope it is defined outside the function and it is accessible outside the function

# updating global variable 


# a = 3

# def num():
#     global a   # this global a mean to update a globaly 
#     a = 5
#     print(a)

# num()
# print(a)



# age = 21

# def std():
#     age = 23
#     print(age)

# print(age) 21
# std() 23


# age = 21

# def std():
#     global age
#     age = 23
#     print(age)

# std() #23
# print(age) #23


# enclosing scope 
# when a function is inside another function, the outer function has enclosing scope for the inner function. 


# def add():  # outer function 
#     a = 5
#     b = 4 
#     def result():   # inner function 
#         result = a + b
#         print(result)
#     result()

# add()

# result() # it gives error because it is not accessible ouside

# how to update enclosing scope 

# using nonlocal to update the value 

# def info():
#     name = "Awais khan"
#     f_name = "Sartaj khan"
#     def std():
#         nonlocal name
#         name = "Waqas khan"
#         print(name)
#         print(f_name)

#     std()

# info()



# multiple nested funtions 

# def university():
#     university = "Abasyn university"

#     def name():
#         name = "Awais khan"

#         def detail():
#             print(university)
#             print(name)

#         detail()
#     name()

# university()

# built in functins 

# that are accessible everywhere without defining them 


# def add():
#     a = 5
#     b = 4
#     def comb():
#         print(a),
#         print(b)
#     comb()

# add()