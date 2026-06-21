""" OOPS - a programming paradigm based on the concept of 'Objects'"""

# class Factory:
#   a = 12 # attribute

#   def hello(self):  #method
#     print("Hello")


# print(Factory().a)
# print(Factory().hello())


# class Factory:
#   def __init__(self,material,zips,pockets):
#     self.material = material
#     self.zips = zips
#     self.pockets = pockets

#   def show(self):
#     print(f"Your object detials are {self.material}, {self.zips}, {self.pockets} ")


# campus = Factory("Cotton",4,5)
# reebok = Factory("leather",9,9)

# campus.show()
# reebok.show()



# class Animals:
#   name = "lions" # class attribute

#   def __init__(self,age):
#     self.age = age # instance attributes

#   def show(self): # instance method
#     print("Showing....")

#   @classmethod
#   def hello(cls):
#     print("inside decorator")

#   @staticmethod
#   def static():
#     print("static method!!!!")



""" 4 Pillars of OOPS """

""" Inheritance"""

# class Parent:
#   a = 12
#   def hello(self):
#     print("inside Parent")

# class Child(Parent):
#   pass

# obj = Child()
# obj.hello()


# class Animal:
#   def __init__(self,name):
#     self.name = name
  
#   def show(self):
#     print("HELOOOOOO")


# class Human(Animal):
#   def __init__(self, name,age):
#     super().__init__(name)
#     self.age = age
  
#   def show(self):
#     print(f"your name : {self.name} and age : {self.age}")
  

# Person1 = Human("VISHAL",21)


# class Factory:
#   def __init__(self,materials,zips):
#     self.materials = materials
#     self.zips = materials


# class BhopalFactory(Factory):
#   def __init__(self, materials, zips,color):
#     super().__init__(materials, zips)
#     self.color = color 

# class PuneFactory(BhopalFactory):
#   def __init__(self, materials, zips, color,pockets):
#     super().__init__(materials, zips, color)
#     self.pockets = pockets

# obj  = PuneFactory()


""" POLYMORPHISM --> smae name , different function """

# class Person1:
#   def show(self):
#     print("Hello i am person 1 ")

# class Person2(Person1):
#   # method overridding
#   def show():
#     print("Hello i am person 2 ")


# obj = Person1()
# obj.show()
# Person2.show()

""" ENCAPSULATION --> hiding internal detials , 
only showing what is needed
Access Modifiers -> public, private(__ double underscore),protected(_)
 """


