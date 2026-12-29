from class_session import ClassSession
from timetable import Timetable

if __name__ == "__main__":
    timetable = Timetable()
    timetable.load()
    timetable.show_all()
    
    while(True):
        print("Select Option (1 or 2 or 3 or 4) from Menu Below:")
        print(" 1. Show Classes")
        print(" 2. Add Class")
        print(" 3. Join a Class")
        print(" 4. Quit")
        userInput = input("Enter your choice: ")
        if userInput == "1":
            timetable.show_all()
        elif userInput == "2":
            unit = input("Enter the unit name: ")
            day = input("Enter the day: ")
            start_time = input("Enter the start time of the unit (HH:MM): ")
            meeting_id = input("Enter the unit meeting ID: ")
            passcode = input("Enter the passcode of the unit: ")

            try:
                classSession = ClassSession(unit, day, start_time, meeting_id, passcode)
                timetable.add_session(classSession)
                timetable.save()
                print("Class Saved.")
            except ValueError as e:
                print(f"Error as {e}")
        elif userInput == "3":
            timetable.show_all()
            try:
                class_join = int(input("What class do you want to join? "))
                timetable.join_class(class_join)
            except ValueError as e:
                print(f"Error: {e}")
        elif userInput == "4":
            break
        else:
            print("Invalid Input, Enter Either 1 or 2 or 3 or 4")   

