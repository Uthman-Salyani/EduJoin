DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
class ClassSession:
    def __init__(self, unit, day, start_time, meeting_id, passcode):
        self.unit = unit
        self.day = day
        self.start_time = start_time
        self.meeting_id = meeting_id
        self.passcode = passcode

    def describe(self):
        return f"{self.unit} | {self.day} {self.start_time} | Meeting ID: {self.meeting_id}"

    def sort_key(self):
        day_key = DAYS.index(self.day)
        return day_key, self.start_time