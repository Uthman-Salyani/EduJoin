from class_session import ClassSession

class Timetable:
    def __init__(self):
        self.sessions = []
    def add_session(self, session):
        self.sessions.append(session)
    def show_all(self):
        for session in sorted(self.sessions, key=ClassSession.sort_key):
            print(session.describe())