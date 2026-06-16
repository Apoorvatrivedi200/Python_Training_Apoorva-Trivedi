#method overriding
class Father:
    def marriage(self):
        print("Marry to Anisha")
class Son(Father):
    def marriage (self):
        print("Marry to mithali")
s=Son()
s.marriage()
