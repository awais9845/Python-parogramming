# add()
# add a single element to sets at the end 

# numbers = {1,2,3,4}
# numbers.add(5)
# print(numbers)

# update()
# used to add multiple element to the sets 


# numbers = {1,2,3,4}
# numbers.update([5,5,6,7])
# print(numbers)


# .remove()
# used to remove the element from the sets 
# numbers = {1,2,3,4}
# numbers = {1,2,3,4}

# numbers.remove(3)
# print(numbers)



# .discard
# remove an element if it does not exist, it will not create any error

# numbers = {1,2,3,4}
# numbers.discard(5)
# numbers.remove(5) #it will give error
# print(numbers)
# print(numbers)


# .clear()
# to remove all the elements from the sets 

# numbers = {1,2,3,4}
# numbers.clear()
# print(numbers)


# .copy()
# to create copy of the sets 

# numbers = { 1,2,3,4}
# numbers_copy = numbers.copy()
# numbers_copy.update([5,6,7,1,3])
# print(numbers_copy)


# mathimathical methods for two sets 

# numbers1 = {1,2,3,4}
# numbers2 = {3,4,5,6}

# print(numbers1.union(numbers2))  #all elements
# print(numbers1.intersection(numbers2)) # only the common elements in both
# print(numbers1.difference(numbers2)) # elements in numbers1 not in numbers2 (1,2)
# print(numbers2.difference(numbers1)) # elements in numbers2 not in numbers1 (5,6)
# print(numbers1.symmetric_difference(numbers2)) # common not included which are in both 
# numbers1.intersection_update(numbers2) # only keep the common elements 
# print(numbers1)
# numbers1.difference_update(numbers2) #Removes elements from the first set that are also present in the second set.
# print(numbers1)
# numbers1.symmetric_difference_update(numbers2)
# print(numbers1)



# a = {3,4}
# b = {3, 4, 5, 6}
# print(a.issubset(b)) # True

# a = {1,2,3,4}
# b = {3, 4, 5, 6}
# print(a.issubset(b)) #False
# print(a.issuperset(b)) #False

# a = {1,2,3,4,5,6}
# b = {3, 4, 5, 6}
# print(a.issuperset(b)) # True

# a = {1,2,3,4}
# b = {3, 4, 5, 6}

# print(a.isdisjoint(b)) #False 
# print(b.isdisjoint(a))  #False
# a = {1,2,3,4}
# b = { 5, 6}
# print(a.isdisjoint(b))
# print(b.isdisjoint(a))



# now with symbols 

# a = {1,2,3,4}
# b = {3,4,5,6}
# c = a | b  # this symbol used for union
# # print(c)

# c  = a & b   # this symbol used for intersection mean common in both
# # print(c) 

# c = a - b   # this used for difference mean in a not included in b 
# # print(c)

# c = a ^ b  # used for the symmetric difference mean non common elements in both 
# # print(c)

# # print(a <= b) # used for the subset 

# print(a >= b) # used for super set 



students = {"awais khan", "waqas khan", "waqar khan", "musa", "eisa"}
students.add("bilal khan")
print(students)

students.update(["saad khan", "hafeez", "abubakar"])
print(students)

students.discard("awais khan")
print(students)