import json
from class_session import ClassSession

class Timetable:
    def __init__(self):
        """Initialise an empty list of Sessions"""
        self.sessions = []

    def add_session(self, session):
        """Appending sessions to the empty list"""
        self.sessions.append(session)

    def show_all(self):
        """Shows all sessions in sorted order; by days of the week and start time"""
        for session in sorted(self.sessions, key=ClassSession.sort_key):
            print(session.describe())

    def save(self):
        """For each session, creating a dict via to_dict() then keeping that data in a list then passing that data to <<classes.json>>"""
        class_list = []
        for session in self.sessions:
            class_list.append(session.to_dict())
        with open("classes.json", "w") as file:
            json.dump(class_list, file, indent=4)

    def load(self):
        try:
            with open("classes.json", "r") as file:
                data = json.load(file)
            for item in data:
                session = ClassSession(item["unit"], item["day"], item["start_time"], item["meeting_id"], item["passcode"])
                self.add_session(session)
        except FileNotFoundError as e:
                    print("Nothing to load")