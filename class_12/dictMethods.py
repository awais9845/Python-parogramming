# methods 

# student = {
#     "name" : "Awais khan", 
#     "position" : 3,
#     "number" : +923039845074
# }

# print(student["position"])
# print(student["number"])

# .get()
# used to get a value from dictionary using it's key 

# print(student.get("position"))
# print(student.get("name"))
# print(student.get("Name")) #none due to case sensitive 

# student = {
#     "name" : "Awais khan", 
#     "position" : 3,
#     "number" : +923039845074
# }

# print(student.get(value, default_value)) if value doesn't exist return default value

# print(student.get("age","name")) # return name not awais khan 

# print(student.get("name", "waqas "))  # return awais khan 

# .keys 
# used to get all the keys from the dictionary 


# .update()
# used to add new key value pairs to the dictionary or update the existance key value pairs
# at a time also can more key value pairs can be added and updated 



# student = {
#     "name" : "Awais khan", 
#     "position" : 3,
#     "number" : +923039845074
# }

# student.update({"grade": "A"})

# print(student)

# student.update({"name": "Waqas khan"})
# print(student)

# .pop()
# used to remove a key value pairs from the dictionary

# dict.pop("key", default_value)

# student = {
#     "name" : "Awais khan", 
#     "position" : 3,
#     "number" : +923039845074
# }

# student.update({"grade": "A"})

# result = student.pop("name", "not found") #awais khan
# print(result)
# result = student.pop("age", "not found") #not found
# print(result)
# print(student)

# .popitem()
# used to remove the last key value pairs in the dictionary 

# student = {
#     "name" : "Awais khan", 
#     "position" : 3,
#     "number" : +923039845074
# }

# print(student.popitem())
# print(student)
# result = student.popitem()

# print(result)


# student = {}

# print(student.popitem()) #it will give error because dictionary is empty

