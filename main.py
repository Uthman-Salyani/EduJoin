from class_session import ClassSession
from timetable import Timetable

if __name__ == "__main__":
    timetable = Timetable()
    timetable.load()
    
    while(True):
        print("Select Option (1 or 2) from Menu Below:")
        print(" 1. Show Classes")
        print(" 2. Quit")
        userInput = input("Enter your choice: ")
        if userInput == "1":
            timetable.show_all()
        elif userInput == "2":
            break
        else:
            print("Invalid Input, Enter Either 1 or 2")   

