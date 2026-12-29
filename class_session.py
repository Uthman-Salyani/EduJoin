import webbrowser

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
class ClassSession:
    """Blueprint of a Class"""
    def __init__(self, unit, day, start_time, meeting_id, passcode):
        self.unit = unit
        if day in DAYS:
            self.day = day
        else:
            raise ValueError("Invalid Day Format - Ensure only the first letter of the day is capitalised or the spelling is correct.")
        self.start_time = start_time
        self.meeting_id = meeting_id
        self.passcode = passcode

    def describe(self):
        """Returns descriptive message of a class"""
        return f"{self.unit} | {self.day} {self.start_time} | Meeting ID: {self.meeting_id}"

    def sort_key(self):
        """Calculates index of the day e.g Monday = 0 and returns the index and start_time of a session - used for sorting | Called in Timetable class as a <<key>> in the sorted() function"""
        day_key = DAYS.index(self.day)
        return day_key, self.start_time
    
    def to_dict(self):
        """Turns a session into a dictionary for saving of Sessions as JSON data"""
        return {"unit": self.unit, 
                "day": self.day,
                "start_time": self.start_time,
                "meeting_id": self.meeting_id,
                "passcode": self.passcode,
                }

    def join(self):
        print(f"Meeting ID: {self.meeting_id}")
        print(f"Passcode: {self.passcode}")
        webbrowser.open("https://teams.microsoft.com")