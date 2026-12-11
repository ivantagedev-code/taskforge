<div align="center">

# TaskForge

A lightweight command-line task and deadline manager to organize, prioritize, and track daily work.

![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Command%20Line-grey)

</div>

---

#### Video Demo: <URL HERE>
#### Description:

**TaskForge** is a command-line task and deadline management application developed in Python as the final project for Harvard's CS50’s Introduction to Programming with Python (CS50P). Designed for fast, distraction-free terminal workflows, TaskForge enables users to create, categorize, prioritize, search, and track tasks with automatic deadline monitoring and persistent local storage.

---

## Features

- **Full Task Lifecycle (CRUD):** Add new tasks, view formatted task tables, edit existing titles/priorities/deadlines, mark tasks as completed, and delete tasks cleanly.
- **Priority & Deadline Tracking:** Assign priority levels (`high`, `medium`, `low`) and strict `YYYY-MM-DD` due dates.
- **Automated Status Calculation:** Dynamically calculates days remaining for pending tasks and highlights `DUE TODAY` or `OVERDUE` tasks alongside a live summary bar.
- **Smart Sorting:** Orders tasks automatically by completion state, deadline urgency, and priority rank so critical work stays at the top.
- **Search & Filtering:** Filter tasks by status (`pending` or `completed`) or search across task titles by keyword.
- **Persistent JSON Storage:** Automatically saves and loads task records in `tasks.json`, gracefully handling missing or empty storage files on first launch.
- **Formatted Terminal Tables:** Uses the `tabulate` (`fancy_grid`) library to render readable ASCII tables directly in the terminal.

---

## Project Structure

- **`project.py`**: Contains the main interactive CLI loop (`main()`) and core modular functions for input validation, date parsing, priority ranking, status evaluation, sorting, searching/filtering, and JSON file persistence.
- **`test_project.py`**: Contains unit tests written with `pytest` verifying date and priority validation, deadline status calculations, task sorting order, and search/filter behavior.
- **`requirements.txt`**: Lists external third-party dependencies (`tabulate`) required to run the application.
- **`.gitignore`**: Excludes local user task data (`tasks.json`), `__pycache__/`, and `.pytest_cache/` from version control.

---

## Design Choices

1. **JSON for Local Persistence:** JSON was selected over CSV because task attributes (such as completion booleans and structured metadata) map natively to Python dictionaries and lists without manual type casting on every read/write cycle.
2. **Pure Helper Functions for Testability:** Core business logic—such as validating deadlines, computing overdue statuses, and sorting task lists—was separated from `input()` and `print()` calls so `pytest` can test edge cases deterministically without mocking terminal I/O.
3. **Graceful Input Validation:** Rather than crashing on malformed dates or invalid menu choices, every input prompt validates user entries and displays clear error feedback before re-prompting.

---

## Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/ivantagedev-code/](https://github.com/ivantagedev-code/)<your-repo-name>.git
   cd <your-repo-name>