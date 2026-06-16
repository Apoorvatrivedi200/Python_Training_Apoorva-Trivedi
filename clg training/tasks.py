# #Task 1:Polymorphism
# class Car:
#     def drive(self):
#         print("car driving")
# class Bike:
#     def drive(self):
#         print("Bike driving")
# class Cycle:
#     def drive(self):
#         print("Cycle driving")
# ca=Car()
# ca.drive()
# b=Bike()
# b.drive()
# cy=Cycle()
# cy.drive()


# #Task 2 : Encapsulation
# class MobilePhone:
#     __battery=100
#     def charge(self):
#         self.__battery+=10
#         print(self.__battery)
#     def use_phone(self):
#        self.__battery-=10
#        print(self.__battery)
#     def check_battery(self):
#         print("Show battery")
# m=MobilePhone()
# m.charge()
# m.use_phone()
# m.check_battery()


# #Tasks 3 : Abstraction
# from abc import ABC,abstractmethod
# class Vehicle(ABC):
#     @abstractmethod
#     def start(self):
#         pass
#     @abstractmethod
#     def stop(self):
#         pass

# class Car(Vehicle):
#     def start(self):
#         print("Car Started")
#     def stop(self):
#         print("Car Stopped")

# class Bike(Vehicle):
#     def start(self):
#         print("Bike Started")
#     def stop(self):
#         print("Bike Stopped")
        
# c=Car()
# c.start()
# c.stop()

# b=Bike()
# b.start()
# b.stop()


#Task 4 : Create a program
# try:
#     a=int(input("Enter any Number"))
#     b=100/a
# except ZeroDivisionError:
#     print("Zero se divide nhi kr sakte!")
# except ValueError:
#     print("Sirf number enter karo!")


age=int(input("Enter Age : "))
if(age<18):
    print("Voting nahi kr skti!")
if(age>=18):
    print("Vote kr skte ho!")
else:
    print("Thank You!")