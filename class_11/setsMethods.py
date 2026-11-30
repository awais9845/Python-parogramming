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

numbers1 = {1,2,3,4}
numbers2 = {3,4,5,6}

# print(numbers1.union(numbers2))  #all elements
# print(numbers1.intersection(numbers2)) # only the common elements in both
# print(numbers1.difference(numbers2)) # elements in numbers1 not in numbers2 (1,2)
# print(numbers2.difference(numbers1)) # elements in numbers2 not in numbers1 (5,6)
print(numbers1.symmetric_difference(numbers2))