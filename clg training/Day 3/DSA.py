# fruits=["Apple","Banana","Mango"]
# # print (fruits[0])

# fruits.append("orange")
# print(fruits)

# fruits.insert(1,"grapes")
# print(fruits)

# fruits.remove("Mango")
# print(fruits)

# fruits.pop()
# print(fruits)

# print(len(fruits))
# print(fruits.sort())


# num=[1,2,3,4,5,6,7,8,9] #slice
# print(num[0:5])
# print(num[5:])
# print(num[:5])
# print(num[::2])


# num=[]
# for i in range(1,6):
#     num.append(i)
# print(num)

# #comprehensive way-one line
# num=[i for i in range(1,6)]
# print(num)
# #even numbers
# evens=[i for i in range(1,11) if i%2==0]
# print(evens)
# #squares
# sq=[i*i for i in range(1,6)]
# print(sq)

# Tasks1
students=["Rahul", "Priya", "Rohan", "Sneha", 
"Amit", "Pooja", "Vikas", "Neha", 
"Raj", "Anita"]
#print first 5 students
print(students[:5])
#print last 5 students
print(students[5:])
#print every 2nd student
print(students[::2])
#add "Riya" at end
students.append("Riya")
print(students)
#remove "rahul"
students.remove("Rahul")
print(students)