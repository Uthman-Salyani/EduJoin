from class_session import ClassSession
from timetable import Timetable

if __name__ == "__main__":
    session1 = ClassSession("DSA", "Monday", "8:00", "123456789", "ab@123")
    print(session1.describe())

    timetable = Timetable()
    timetable.add_session(ClassSession("COA", "Tuesday", "10:00", "987654321", "xyz789"))
    timetable.add_session(ClassSession("DSA", "Monday", "08:00", "123456789", "abc123"))
    timetable.show_all()
    timetable.save()

    print(ClassSession.__doc__)