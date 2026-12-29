import json
from class_session import ClassSession

class Timetable:
    def __init__(self):
        """Initialise an empty list of Sessions"""
        self.sessions = []

    def add_session(self, session):
        """Appending sorted sessions to the empty list"""
        self.sessions.append(session)
        self.sessions.sort(key=ClassSession.sort_key)

    def show_all(self):
        """Shows all sessions"""
        for number, session in enumerate(self.sessions):
            print(f"{number + 1}. {session.describe()}")

    def save(self):
        """For each session, creating a dict via to_dict() then keeping that data in a list then passing that data to <<classes.json>>"""
        class_list = []
        for session in self.sessions:
            class_list.append(session.to_dict())
        with open("classes.json", "w") as file:
            json.dump(class_list, file, indent=4)

    def load(self):
        """Retrieving classes from classes.json with safety"""
        try:
            with open("classes.json", "r") as file:
                data = json.load(file)
            for item in data:
                session = ClassSession(item["unit"], item["day"], item["start_time"], item["meeting_id"], item["passcode"])
                self.add_session(session)
        except FileNotFoundError as e:
                    print("Nothing to load")

    def join_class(self, number):
        """Enables user to join a select class"""
        if number <= 0 or number > len(self.sessions):
            raise ValueError("Please Select an Appropriate Class")
        join_session = self.sessions[number - 1]
        join_session.join()
