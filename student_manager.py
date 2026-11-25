from file_handler import * 

def validateID(id):
    studentData = stLoad()
    if (id == studentData["student_id"]):
        return True
    else:
        return False
    

def stAdd():
    stId = input("Enter Student ID :")
    if(validateID(stId)):
        stId = input("Enter Student ID :")
        
        
    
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
