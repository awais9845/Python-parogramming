from functools import reduce

# map 


# applies the function to every element of list or tuple and return the updated value or object

# syntax 
# map(function, iterable)

# list_1 = [1,2,3,4,5,6]

# result = list(map(lambda x: x *2, list_1))
# print(result)


# def square(num):
#     return num **2

# result = list(map(square, list_1))

# print(result)


# list_1 = [1,2,3,4,5,6,7,8,9,10]


# def square(num):
#     return num ** 2

# result = list(map(square, list_1))
# print(result)


# temperature in celcius

# C = [37,35,38]


# def F(num):
#     return (num * 9 /5 ) + 32

# result = list(map(F, C))
# print(result)

# names = ["Awais khan", "Waqar khan", "bilal", "waqas khan", "abubakar" , "hafeez", "ismail"]


# def upperCase(name):
#     print(name.lower())
#     return name.upper()

# result = list(map(upperCase, names))
# print(result)

# filter 

# used to select only a specific element from list tuple or set etc.

# syntax

# filter(function, iterable)


# numbers = [1,2,3,4,5,6,7,8]



# def even(num):
#     if num % 2 == 0:
#         print(num)


# result = list(map(even, numbers))



# names = ["Awais khan", "Waqar khan", "bilal", "waqas khan", "abubakar" , "hafeez", "ismail"]

# def char(name):
#     if len(name) > 5:
#         print(name)

# result = list(filter(char, names))


# numbers = [1,2,3,4,5,6,7,8]


# result = list(filter(lambda x: x % 2 == 0, numbers))
# print(result)


# reduce
# used to iterate on each element and combine all values and return only sigle value 

# syntax 

# reduce(function, iterible, initializer)

# numbers = [29,3,54,34,64]

# result = reduce(lambda a , b : a + b, numbers)
# print(result)



# names = ["awais", "waqas", "waqar"]

# result = reduce(lambda x, y : x + " " + y, names)
# print(result)
# result = reduce(lambda x, y : x + y, names)
# print(result)

# name1 = "awais khan"
# name2  = "waqas khan"

# result = reduce(lambda x , y : x +" "+ y , [name1, name2])
# print(result)


