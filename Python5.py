<<<<<<< HEAD
s = {10, 20, 30, 40, 50}
s.add(60)
s.remove(20)
s.update([70, 80])  #adding multiple values to the set
print("Set after adding and removing elements:", s) #printing the set after adding and removing elements
print("Final Set:", s)#printing the final set


my_list = [10, 20, 30, 20, 40, 10, 50]
# Convert list into set
my_set = set(my_list)
print("Original List:", my_list) #printing the original list
print("Converted Set:", my_set) #printing the converted set
print("Type:", type(my_set)) #printing the type of the converted set


s = {10, 20, 30, 40, 50}
print("Set:", s) #printing the set
print("Minimum:", min(s)) #printing the minimum value of the set
print("Maximum:", max(s)) #printing the maximum value of the set
s.remove(20) #removing the value 20 from the set
print(s) #printing the set after removing the value 20
s.discard(50) #discarding the value 50 from the set
print(s)

s.pop() #removes and returns an arbitrary element from the set
print("After pop:", s)

s1 = {10, 20, 30, 40}
s2 = {30, 40, 50, 60}
s3 = s1.intersection(s2)
=======
s = {10, 20, 30, 40, 50}
s.add(60)
s.remove(20)
s.update([70, 80])  #adding multiple values to the set
print("Set after adding and removing elements:", s) #printing the set after adding and removing elements
print("Final Set:", s)#printing the final set


my_list = [10, 20, 30, 20, 40, 10, 50]
# Convert list into set
my_set = set(my_list)
print("Original List:", my_list) #printing the original list
print("Converted Set:", my_set) #printing the converted set
print("Type:", type(my_set)) #printing the type of the converted set


s = {10, 20, 30, 40, 50}
print("Set:", s) #printing the set
print("Minimum:", min(s)) #printing the minimum value of the set
print("Maximum:", max(s)) #printing the maximum value of the set
s.remove(20) #removing the value 20 from the set
print(s) #printing the set after removing the value 20
s.discard(50) #discarding the value 50 from the set
print(s)

s.pop() #removes and returns an arbitrary element from the set
print("After pop:", s)

s1 = {10, 20, 30, 40}
s2 = {30, 40, 50, 60}
s3 = s1.intersection(s2)
>>>>>>> febf9e66becc692f7b5869b12f6c47cfb010037b
print("Intersection:", s3)