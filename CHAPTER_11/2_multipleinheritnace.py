class Father:
    def skills(self):
        print("Father: Gardening")

class Mother:
    def skills(self):
        print("Mother: Cooking")

class Child(Father, Mother):   # Multiple inheritance
    def skills(self):
        print("Child: Coding")

c = Child()
c.skills()


