# higher order function

# a function which take another function as arguments is known as higher order function

# syntax

# def functionname(otherfunction):
#     otherfunction


# def greet():
#     print("Hello!")


# def display(fun):
#     fun()

# display(greet)



def num(a):
    print("my name is awais khan ")
    print(a)



num(3)

def add(a,b):
    num(3)
    print(b)

add(a=num, b= 4)