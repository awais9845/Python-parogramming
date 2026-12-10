# *arg

# used to accept multiple positional arguments 
# positional arguments are accessible through index and store them in tuple 

# def add(*arg):
#     print(arg[0])
#     # print(sum(arg))

# add(3,2,4,3,42,3)

# *arg are immutable


# def std(*arg):
#     print(arg[0])
#     # arg[0] = "ali"
#     print(arg[0])
#     # arg[1] = 22

# std("Awais khan", 21 )


# **kwarg

# used to accept multiple keyword arguments 
# they are stored in dictionary and accessible like dictionary

# **kwarg are updatable 

# def info(**kwarg):
#     print("name:" ,kwarg["name"])
#     print("f/name: ", kwarg["f_name"])
#     print("age: ", kwarg["age"])

# info(name="awais", f_name= "sartaj khan", age = 21)



# def info(**kwarg):
#     kwarg["name"] = "Ali"
#     print("name: ", kwarg["name"])
#     print("f/name: ", kwarg["f_name"] ) 
#     print("age: ", kwarg["age"])

# info(name="awais", f_name= "sartaj khan", age = 21)


# Lambda Functions

# a function that we create without using the def and having no name  and we store that function into a variable
# it is small and one line function 

# syntax 
# variable = lambda arguments : exprestion

# if more than one line 
# varialbe = lamda arguments : (
#     expression 
# )

# for example 

# add = lambda a , b: (
#     print(a + b), print(a - b)
#     )

# add(3,2)

# multiply = lambda *arg: (
#     print(arg[0] * arg[1])
# )

# multiply(2,3)


# info = lambda **kwarg : (
#    print( "name: " ,kwarg["name"]),
#    print("f_name: ", kwarg["f_name"] ) 
# )


# info(name= "Awais khan", f_name = "Sartaj khan")


# recursive function
# a function that calls again and again until the condition inside become false 


# def count(num):
#     if num == 0:
#         return
    
#     print(num)
#     count(num - 1)

# count(8)

# def fact(num):
#     if num == 1:
#         return 1
    
#     return num * fact(num - 1)

# # print(fact(4))

# def fact(num):
#     if num == 1:
#         return 1

#     total = num * fact(num - 1)  
#     return total

# print(fact(4))
