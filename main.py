from student_manager import *

choice = True

while (choice == True):
    print("====================================")
    print("     STUDENT MANAGEMENT SYSTEM")
    print("====================================")

    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Calculate Student Result")
    print("7. Exit")

    ch = int(input("Enter Your Choice: "))
    
    if ch==1:
        stAdd()