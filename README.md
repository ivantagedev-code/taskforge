# TaskForge
#### Video Demo: <URL HERE>
#### Description:

**TaskForge** is a lightweight command-line task and deadline manager written in Python for CS50’s Introduction to Programming with Python (CS50P). It allows users to add, prioritize, edit, filter, search, and track tasks with persistent JSON storage and formatted terminal tables.

## Features
- Add, view, edit, complete, and delete tasks via an interactive CLI menu
- Assign priority levels (`high`, `medium`, `low`) and deadlines (`YYYY-MM-DD`)
- Automatic deadline status tracking (days remaining, due today, and overdue alerts)
- Search tasks by keyword and filter by completion status (`pending` / `completed`)
- Persistent local storage using `tasks.json` and formatted grid output via `tabulate`

## Project Structure
- `project.py` — Main CLI application, menu loop, validation, sorting, and storage logic
- `test_project.py` — Unit tests built with `pytest`
- `requirements.txt` — External Python dependencies (`tabulate`)

## Installation & Usage
```bash
pip install -r requirements.txt
python project.py