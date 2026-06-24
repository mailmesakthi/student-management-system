students = {}

while True:
    print("\nSTUDENT MANAGEMENT SYSTEM")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        roll = input("Enter Roll No: ")
        name = input("Enter Name: ")
        students[roll] = name
        print("Student Added Successfully!")

    elif choice == "2":
        if students:
            print("\nStudent Records")
            for roll, name in students.items():
                print(f"Roll No: {roll} | Name: {name}")
        else:
            print("No records found!")

    elif choice == "3":
        roll = input("Enter Roll No to Update: ")
        if roll in students:
            students[roll] = input("Enter New Name: ")
            print("Record Updated Successfully!")
        else:
            print("Student Not Found!")

    elif choice == "4":
        roll = input("Enter Roll No to Delete: ")
        if roll in students:
            del students[roll]
            print("Record Deleted Successfully!")
        else:
            print("Student Not Found!")

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")