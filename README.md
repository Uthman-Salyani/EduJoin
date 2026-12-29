# EduJoin

## About
- EduJoin is a command-line app that keeps my online class details in one place, so I don't have to search my timetable for a Teams meeting ID and passcode before every lesson.
-  I'm also using it to learn Advanced Python
 
## Features
- Add a class with its unit, day, start time, meeting ID and passcode
- View classes sorted by day and time
- Join a class: shows the meeting ID and passcode, and opens Teams
- Saves classes to a local JSON file
- Rejects invalid day names

## How To Run
- Requirements: Python 3

```bash
git clone https://github.com/Uthman-Salyani/edujoin.git
cd edujoin
python3 main.py
```
- Type days with a capital first letter (e.g. `Monday`) and times as `HH:MM`.

## Privacy
- Classes, including passcodes, are saved unencrypted in `classes.json` on your computer. 
- Don't commit or share that file.

## Planned
- Web version with Django
- User accounts and login
- REST API