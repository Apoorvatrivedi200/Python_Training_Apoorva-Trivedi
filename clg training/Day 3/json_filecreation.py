# f=open("test.txt","w")
# f.write("hello world")
# f.close()
# print("file created!")

# f=open("test.txt","r")
# constant=f.read()
# print(constant)
# f.close()

# f=open("text.txt","a")
# f.write("\nnew line added")
# f.close()
# print("data added")



# f=open("student.txt","w")
# f.write("Students and their marks")
# f.close()
# print("file created!")

# with open("student.txt","a") as f:
#     f.write("\nstudents\tMarks")
#     f.write("\nApoorva\t\t99")
#     f.write("\nYash\t\t82")
#     f.write("\nArpita\t\t92")
#     f.write("\nArnav\t\t70")
#     f.write("\nJohn\t\t88")
#     f.close()
# print("student saved")

with open("example.txt","w") as file:
    try:
        data=file.read()
    finally:
        file.close()  #Guarantees the file closes even if an error occurs
    
#The modern,recommended way
with open("example.txt","r") as file:
    data=file.read()
    print(data)
#The file is automatically closed right here!