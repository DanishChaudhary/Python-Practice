# Class and its accessing

# class Factory:
#     species = "Dog"

#     def sound (self):
#         print("Dog is barking")

#     print("This is in a class")

# print(Factory().species)
# Factory().sound()


# Understanding the Objects
# class Factory:
#     species = "Dog"

#     def sound (self):
#         print("Dog is barking")

#     print("This is in a class")

# # Objects..........
# obj = Factory()
# print(obj.species)
# obj.sound()


# class Factory:
#     def __init__(self, material, zips, pockets): # Parameter
#         self.material = material  # Constructor
#         self.zips = zips
#         self.pockets = pockets

#     def show(self):
#         print(f"Your object details are {self.material} {self.zips} {self.pockets}")

# reebok = Factory("leather", 3, 2) # Arguments
# campus = Factory("nylon", 4, 6)
# campus.show()


class Animal:
    def __init__(self, age):
        self.age = age #Instance Attribute

    def show(self): #Intance method
        print(f"Your age is {self.age}")
    
    @classmethod
    def name(cls):
        print("This is cow")

    @staticmethod
    def static():
        print("this is static method")


obj = Animal(25)
obj.show()
obj.name()
obj.static()
