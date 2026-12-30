
# read a file 

# f = open("info.txt", "r")


# result = f.read()
# print(result)


# with open("info.txt", "r") as f:
#     result = f.read()
#     print(result)

# write to a file 
# f = open("info.txt", "w")

# result = f.write("waqas khan")
# print(result)


f = open("info.txt", "a")

result = f.write("\nthis is the most important part ")

print(result)


f = open("mypackage.txt", "x")

result = f.write("\nthis is new file")
print(result)