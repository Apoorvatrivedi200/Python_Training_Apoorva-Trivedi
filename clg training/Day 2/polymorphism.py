class Dog:
    def sound(self):
        print("dog says woof!!")
class Cat:
    def sound(self):
        print("cat says meow!!")
class Cow:
    def sound(self):
        print("cow says moo!!")
#same method name=sound()
#different behavior
d=Dog()
d.sound()
c=Cat()
c.sound()
co=Cow()
co.sound()