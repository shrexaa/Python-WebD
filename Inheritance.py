#Single Inheritance
class Animal:
    def eat(self):
        print("Animal is eating")
    def sleep(self):
        print("Animal is sleeping")
class Dog(Animal):
    def bark(self):
        print("Dog is barking")
obj = Dog()
obj.eat()
obj.sleep()
obj.bark()

#Multiple Inheritance
class Flyer:
    def fly(self):
        print("Flying")
class Swimmer:
    def swim(self):
        print("Swimming")
class Duck(Flyer, Swimmer):
    pass
d=Duck()
d.fly()
d.swim()

#Multilevel Inheritance
class Animal:
    def speak(self):
        print("Animal is speaking")
class Mammal(Animal):
    def walk(self):
        print("Mammal is walking")
class Dog(Mammal):
    def bark(self):
        print("Dog is barking")
d = Dog()
d.speak()
d.bark()

#Hierarchical Inheritance
class Animal:
    def speak(self):
        print("Animal is speaking")
class Dog(Animal):
    def bark(self):
        print("Dog is barking")
class Cat(Animal):
    def meow(self):
        print("Cat is meowing")
d = Dog()
c = Cat()
d.speak()
d.bark()
c.speak()
c.meow()

#Hybrid Inheritance
class Animal:
    def speak(self):
        print("Animal is speaking")
class Mammal(Animal):
    def walk(self):
        print("Mammal is walking")
class Swimmer(Animal):
    def swim(self):
        print("Swimmer is swimming")
#multilevel
class Fish(Swimmer):
    def swim_fast(self):
        print("Fish is swimming fast")







#super function
class Animal:
    def __init__(self, name):
        self.name = name
        self.name