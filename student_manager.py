from file_handler import * 

def validateID(id):
    studentData = stLoad()
    for i in studentData:
        if (id == i["student_id"]):
            return True
        else:
            return False

def getText(prompt):
    while True:
        value = input(prompt)

        if value:
            return value

        print("This field is required!")


def getInt(prompt, minValue=None, maxValue=None):
    while True:
        try:
            value = int(input(prompt))

            if minValue is not None and value < minValue:
                print(f"Value must be at least {minValue}")
            elif maxValue is not None and value > maxValue:
                print(f"Value must not exceed {maxValue}")
            else:
                return value

        except ValueError:
            print("Please enter a valid number!")

    
def stAdd():
    stData = {}
    # Student ID
    while True:
        sid = getText("Enter Student ID: ")

        if validateID(sid):
            print("ID Already Exists! Try Again")
        else:
            break

    # Student Details
    stName = getText("Enter Student Name: ")

    stAge = getInt("Enter Student Age: ", minValue=0)

    stClass = getInt("Enter Student Class: ", minValue=1)

    # Student Marks
    pythonMarks = getInt("Enter Marks in Python: ", 0, 100)

    mathsMarks = getInt("Enter Marks in Maths: ", 0, 100)

    engMarks = getInt("Enter Marks in English: ", 0, 100)

    # Store or process student details here
    stData["student_id"] = sid    
    stData["name"] = stName   
    stData["age"] = stAge    
    stData["class"] = stClass
    stData["marks"] = {"python": pythonMarks,"mathematics": mathsMarks,"english": engMarks}
    
    print(stData)    
    
        
    
def stView():
    None
    
def stSearch():
    None

def stUpdate():
    None

def stDelete():
    None

def stResult():
    None
