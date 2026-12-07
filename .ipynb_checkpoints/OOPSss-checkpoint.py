class Student: # class for student 
    def __init__(self, name, age):# constructor to initialize name and age
        self.name = name # initialize name
        self.age = age # initialize age
    def display(self):# method to display name and age
        print("Name:", self.name) # print name
        print("Age:", self.age)# print age
s1 = Student("Shreya", 21) # create object of Student class
s1.display() # call display method



class Human:
    def __init__(self, name, age, gender, city):
        self.name = name
        self.age = age
        self.gender = gender
        self.city = city 
    def display_info(self):
        print(('Name:', self.name))
        print(('Age:', self.age))
        print(('Gender:', self.gender))
        print(('City:', self.city))
obj = Human("Tarzan", 25, "Male", "Jaipur")

print("Before deleting:")
obj.display_info()
del obj.city
print("\nAfter deleting city:")
print("Name:", obj.name)
print("Age:", obj.age)
print("Gender:", obj.gender)
hasattr(obj, 'city')  # Check if the 'city' attribute exists


price = 1000
discount = 20
discount_amount = (price * discount) / 100
final_price = price - discount_amount
print("Original Price:", price)
print("Discount:", discount_amount)
print("Final Price:", final_price)