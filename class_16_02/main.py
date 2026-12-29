# import pandas as pd

# numbers = pd.array([1,2,3,4,5])

# print("numbers: ", numbers)



# data = {
#     "Name": ["Ali", "Ahmad", "Awais"],
#     "Age": [20, 21, 22],
#     "Marks": [85, 90, 95]
# }

# df = pd.DataFrame(data)
# print(df)


# exception handling 
# if there is an error it will show that and it will run the next code 


# try: 
#     numbers = int(input("Enter a number: "))
#     for i in range(1, numbers):
#         print(i)
# except ValueError:
#     print("invalid number")

# print("next code")




numbers = [1,2,3,45]



try:
    num = int(input("Enter an index to get the value: "))
    print(numbers[num])

except ValueError:
    print("Please enter an integer.")


except IndexError:
    print("Enter lower index which is in range(5): ")

except TypeError:
    print("Enter a an integer")

print("import code ")