# class myclass:
#     __privatevar = 27
#     def __primath(self):
#         print("I'm inside my class") 
#     def hello(self):
#         print(myclass.privatevar)
# foo = myclass()
# foo.hello()
# foo.__primath 


# class computer:
#     def __init__(self):
#         self.__max = 900
#     def sell(self):
#         print("selling price : {}".format(self.__max))
#     def setmax(self,price):
#         self.__max = price 
# c = computer()
# c.sell()
# c.__max = 1000
# c.sell()
# c.setmax(1000)
# c.sell 


class point:
    def __init__(self,x = 0,y = 0):
        self.x = x
        self.y = y 
    def __str__(self):
        return "({0},{1})".format(self.x,self.y)
P1 = point(2,3)
print(P1)