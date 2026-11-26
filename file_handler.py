import json

# Function For Read
# Function For Write

def stLoad():
    with open("data/student.json", "r", encoding="utf-8") as file:
        stData = json.load(file)

    return stData

def stSave():
    None

stLoad()