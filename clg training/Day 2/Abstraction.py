# Hiding internal implementation and showing only essential information
from abc import ABC,abstractmethod
# #blueprint
# class ATM(ABC):
#     @abstractmethod
#     def withdraw(self):
#         pass
#     @abstractmethod
#     def check_balance(self):
#         pass
    
# class SBI(ATM):
#     def withdraw(self):
#         server="SBI CORE BANKING SERVER"
#         language="JAVA 8"
#         database="Oracle DB"
#         print("Cash Withdrawn successfully")
        
#     def check_balance(self):
#         server="SBI CORE BANKING SERVER"
#         language="JAVA 8"
#         database="Oracle DB"
#         print("Balance:10000")
        
# sbi=SBI()
# sbi.withdraw()
# sbi.check_balance()

class Principal(ABC):
    @abstractmethod
    def wear_uniform(self):
        pass
    @abstractmethod
    def do_homework(self):
        pass
class Student(Principal):
    def wear_uniform(self):
        print("uniform pehen liya")
    def do_homework(self):
        print("homework kr liya")
s=Student()
s.wear_uniform()
s.do_homework()
