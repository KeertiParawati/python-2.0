class family:
    def __init__(self,eye,height):
        self.eye = eye
        self.height = height
    def triaes(self):
        print("eye color",self.eye)
        print("height",self.height)

class kid(family):
    def __init__(self,name,age,eye,height):
        self.name = name
        self.age = age
        super().__init__(eye,height)
    def triaes(self):
        print("name",self.name)
        print("age",self.age)
        super().triaes()
    def hobby(self,hobby):
        print(self.namb," loves ",hobby)

child = kid("vibhav",10,"brown",140)
child.triaes()
child.hobby("football")
print("is kid a subclass of family ",issubclass(kid,family))