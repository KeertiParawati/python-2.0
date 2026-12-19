
# from abc import ABC, abstractmethod
# class Absclass(ABC):
#     def print(self,x):
#         print("Passed value: ", x)
#         @abstractmethod
#         def task(self):
#             print("we are inside Absclass task")
# class test__class(Absclass):
#     def task(self):
#         print("we are inside test__class task")
# test__obj = test__class()
# test__obj.task()
# test__obj.print(100) 


# from abc import  ABC, abstractmethod
# class Animal(ABC):
#     def move(self):
#         pass

# class Human(Animal):
#     def move(self):
#         print("I can walk and run ")

# class snake(Animal):
#     def move(self):
#         print("I cam crawl")

# class dog(Animal):
#     def move(self):
#         print("I can bark")

# class lion(Animal):
#     def move(self):
#         print("I can roar")

# R = Human()
# R.move()

# K = snake()
# K.move()

# R = dog()
# R.move()

# K = lion()
# K.move()


class India():
    def capital(self):
        print("New DeLhi is the capital of India.")

    def language(self):
        print("Hindi is the most widly spoken language of India.")

    def type(self):
        print("India is a developing country.")


class USA():
    def capital(self):
        print("Washington,D.C. is the capital of USA")

    def language(self):
        print("English is the primary language of USA")

    def type(self):
        print("USA is developing country")

obj__ind = India()
obj__usa = USA()


for country in (obj__ind, obj__usa):
    country.capital()
    country.language()
    country.type()