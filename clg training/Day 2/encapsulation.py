# class Instagram:
#     __password="Apoorva1234"
#     __followers=500
#     def change_password(self,old,new):
#         if old==self.__password:
#             self.__password=new
#             print("password changed successfully!!")
#         else:
#             print("wrong password")
#     def add_follower(self):
#         self.__followers+=1
#         print(f"New Follower ! Total:{self.__followers}")
#     def get_follower(self):
#         print(f"Followers!{self.__followers}")
    
# #object
# acc=Instagram()
# acc.change_password("apoorva@123","newpass@456")
# acc.add_follower()
# acc.get_follower()

# #Direct access nhi milega 
# print(acc.__password)  #Error!
# print(acc.__followers) #Error!


class Mobile:
    __battery=100
    def check_battery(self):
        print(self.__battery)
m=Mobile()
m.check_battery()