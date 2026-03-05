# 2️⃣ Student Record System

# Concepts used
# dictionary
# nested dictionary
# loops

# Example structure:

# students = {
#     "Aravinth": {"age":24, "marks":85},
#     "Ravi": {"age":23, "marks":78}
# }

# Features

# Add student
# Show all students
# Update marks
# Delete student

# students={}


# def details():
#     while True:
#         name = input("Enter name of the student : ")
#         if name == "":
#           print("No name Enter!!")
#         elif name in students:
#           print("Name is already available")
#         elif name.isdigit():
#            print("name must be characters")
#         else:
#          break

#     while True:
#        age = input("Enter age :")
#        if age == "":
#           print("age is not entered")
#        elif not age.isdigit():
#           print("age must be in digit")
#        else:
#           break
          
#     while True:
#        marks =input("Enter marks : ")
#        if marks == "":
#           print("Marks is not entered")
#        elif not marks.isdigit():
#           print("mark must be digits")
#        else:
#          break
       
#     students[name]={"age" : int(age),"marks" : int(marks)}
#     print(" ")
# def prin(): 
#    print("welcome!!")
#    print("1.To add student details : ")
#    print("2.To View all student details")
#    print("3.Update Details")
#    print("4.Delete Student")

# prin()
# def option():
#    choose = int(input("Enter option to continue :"))
#    return choose

# choose = option()

# if choose == 1:
#    r = int(input("Enter how many students details you need to add : "))
#    for i in range(r):
#      details()
#      prin()
#      choose=option()
# elif choose == 2:
#    for name,data in students.items():
#       print(data,name)
#       prin()
#       choose=option()
# elif choose == 3:
   
#    n=input("Enter name to select :")
#    if n in students:
#       print("1.to update name")
#       print("2.update age")
#       print("3.marks")

#       c=int(input("Enter choice : "))
#       if c == 1:
#          nn=input("Enter updated name : ")
#          students[nn]=students[n]
#          del students[n]
#          print("name is update")
         
#       elif c == 2:
#          na=int(input("Enter new age : "))
#          students[n]["age"]=na
#       elif c == 3:
#          nm=int(input("Enter new marks : "))
#          students[n]["marks"]=nm
      
#    else:
#     print("No name avilable")
#     prin()
#     choose=option()
# elif choose == 4:

#    n=input("Enter name: ")
#    if n in students:
#       del students[n]
   
students = {}

def details():
    while True:
        name = input("Enter name of the student : ")
        if name == "":
            print("No name Enter!!")
        elif name in students:
            print("Name is already available")
        elif name.isdigit():
            print("name must be characters")
        else:
            break

    while True:
        age = input("Enter age : ")
        if age == "":
            print("age is not entered")
        elif not age.isdigit():
            print("age must be in digit")
        else:
            break

    while True:
        marks = input("Enter marks : ")
        if marks == "":
            print("Marks is not entered")
        elif not marks.isdigit():
            print("mark must be digits")
        else:
            break

    students[name] = {"age": int(age), "marks": int(marks)}
    print("Student added successfully\n")


def prin():
    print("\nwelcome!!")
    print("1. To add student details")
    print("2. To View all student details")
    print("3. Update Details")
    print("4. Delete Student")
    print("5. Exit")


def option():
    choose = int(input("Enter option to continue : "))
    return choose


while True:

    prin()
    choose = option()

    if choose == 1:
        r = int(input("Enter how many students details you need to add : "))
        for i in range(r):
            details()

    elif choose == 2:
        if len(students) == 0:
            print("No student records available")
        else:
            for name, data in students.items():
                print("Name:", name, "Age:", data["age"], "Marks:", data["marks"])

    elif choose == 3:
        n = input("Enter name to select : ")

        if n in students:
            print("1. to update name")
            print("2. update age")
            print("3. update marks")

            c = int(input("Enter choice : "))

            if c == 1:
                nn = input("Enter updated name : ")
                students[nn] = students[n]
                del students[n]
                print("Name updated")

            elif c == 2:
                na = int(input("Enter new age : "))
                students[n]["age"] = na
                print("Age updated")

            elif c == 3:
                nm = int(input("Enter new marks : "))
                students[n]["marks"] = nm
                print("Marks updated")

        else:
            print("No name available")

    elif choose == 4:
        n = input("Enter name: ")

        if n in students:
            del students[n]
            print("Student deleted")
        else:
            print("Student not found")

    elif choose == 5:
        print("Program ended")
        break

    else:
        print("Invalid option")