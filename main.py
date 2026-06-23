print("welcome to student record system")

def add_student():
    roll = input("Roll No: ")
    name = input("name:")
    marks = input("Marks: ")
     
    with open ("student.txt","a") as f:
        f.write(f"{roll},{name},{marks}\n")
        print("student added")

def display_students():
    with open("student.txt", "r") as f:
        print(f.read())

def search_student():
    roll = input("Enter Roll no: ")
    with open("student.txt","r") as f:
        for line in f:
            data = line.strip().split(",")

            if data[0] == roll:
                print("Student found")
                print(line)

def delete_student():
    roll = input("Enter Roll No:")
    with open("student.txt", "r") as f:
        lines = f.readlines()
    with open("student.txt","w") as f:
        for line in lines:
            data = line.strip().split(",")
            if data[0] != roll:
                f.write(line)
                print("student Deleted")

def perfomance_report():
     with open("student.txt","r") as f:
         for line in f:
             data = line.strip().split(",")
             marks = int (data[2])
             if marks >= 75:
                 print(data[1], "PASS")
             else:
                 print(data[1], "FAIL")
             
while True:
    print("\n STUDENT RECORD SYSTEM \n")
    print("1.Add Student")
    print("2.Display students")
    print("3.Search students")
    print("4.Delete students")
    print("5.Report students")
    print("6.Exit")

    choice = input("Enter your choice")
    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        perfomance_report()
    elif choice == "6":
        break
    else:
        print("Invalid choice")


