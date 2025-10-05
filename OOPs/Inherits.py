# Inheritance in Python
# class Factory: #Parent Class
#     a = "An attribute insite factory"
#     def hello(self):
#         print("This is a method mentioned inside factory")

# class subFactory(Factory): #Child class/ subclass
#     pass

# obj = Factory() 
# obj2 = subFactory()
# print(obj2.a)
# obj2.hello()

#Constructor in inheritence
# class Animal:
#     def __init__(self, name):
#         self.name = name

#     def show(self):
#         print(f"Your name is {self.name}")
    
# class Human(Animal):
#     pass

# obj = Animal("Lion")
# obj2 = Human("Dev")

# obj.show()
# obj2.show()



# class Animal:
#     def __init__(self, name):
#         self.name = name

#     def show(self):
#         print(f"Your name is {self.name}")
    
# class Human(Animal):
#     def __init__(self, name, age):
#         super().__init__(name)    # it target parent class
#         self.age = age

#     def show(self):
#         print(f"Your name is {self.name} and age is {self.age}")

# obj = Animal("Lion")
# obj2 = Human("Dev", 25)

# obj2.show()
# obj.show()


# Multi Inheritance
# class Animal:
#     def __init__(self, name):
#         pass

# class Human:
#     def __init__(self, name, age):
#         pass

# class Robots(Animal, Human):
#     name2 = "MURO0"

# obj = Robots("naem")
# print(obj.name)


# Multi-level Inheritace

# class Factory:
#     def __init__(self, material, zips):
#         self.material = material
#         self.zips = zips

# class BijnorFactory(Factory):
#     def __init__(self, material, zips, color):
#         super().__init__(material, zips)
#         self.color = color

# class PuneFactory(BijnorFactory):
#     def __init__(self, material, zips, color, pockets):
#         super().__init__(material, zips, color)
#         self.pockets = pockets

# obj = PuneFactory("no", "zip", "red", "length")
