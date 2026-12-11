import json
from tabulate import tabulate
from datetime import datetime

FILENAME = "tasks.json"
# Python sorts words alphabetically so we turn each word into number
PRIORITY_ORDER = {"high": 0, "medium": 1, "low": 2}

# A function to write tasks to a json file
def tasks_to_json(tasks, filename):
    # validate that tasks is a list
    if not isinstance(tasks, list):
        raise ValueError("Tasks must be a list")
    for task in tasks:
        # Ensure all task are dictionary
        if not isinstance(task, dict):
            raise ValueError(f"{task} must be a dictionary")
    try:
        with open(filename, "w", encoding="utf-8") as file:
            # dump() converts tasks list into file in json format
            # dumps() converts tasks list to json but return as a string instead of a file
            json.dump(tasks, file, indent=1)
    except OSError as e:
        # e is used to print the exact error message
        print(f"✘ Could not save tasks: {e}")

# A function to load everything in json file to our tasks list
def load_tasks(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            # load() --> Read from a file on your computer.
            data = json.load(f)
            return data if isinstance(data, list) else []
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("ℹ Saved file is damaged. Starting with an empty list.")
        return []

# To check if a date is valid (returns True or False)
def is_valid_deadline(text):
    if len(text) != 10:
        return False
    try:
        # strptime turns the text into a date
        datetime.strptime(text, "%d-%m-%Y")
        return True
    except ValueError:
        return False

# To get deadline as a date
def deadline_date():
    while True:
        deadline = input("Deadline (dd-mm-yyyy): ").strip()
        if is_valid_deadline(deadline):
            return deadline
        print("✘ Use dd-mm-yyyy")

# Sort key: incomplete first, then priority, then earliest deadline
def task_sort_key(task):
    due = datetime.strptime(task['deadline'], "%d-%m-%Y")
    # Here priority is checked before the deadline
    # In PRIORITY_ORDER[task['priority']] --> task['priority'] is checked first and its result is checked in PRIORITY_ORDER
    return (task['status'] == "completed", PRIORITY_ORDER[task['priority']], due)

# To get right input
def correct_input(prompt):
    while True:
        reply = input(prompt).strip()
        if reply != "":
            return reply
        print("✘ This field can't be empty")

def ask_priority():
    while True:
        priority = input("Priority (high/medium/low): ").strip().lower()
        if priority in ("high", "medium", "low"):
            return priority
        print("✘ Type high, medium or low")

# to add task to the list tasks
def add_tasks(tasks):
    task = {}
    task['title'] = correct_input("Title: ")
    task['description'] = correct_input("Description: ")
    task['deadline'] = deadline_date()
    task['priority'] = ask_priority()
    task['status'] = "pending"
    tasks.append(task)
    tasks_to_json(tasks, FILENAME)
    print("✔ Task added successfully!")

# To get the status text for a task
def get_status_text(deadline, status, today):
    if status == "completed":
        return "Done"
    due = datetime.strptime(deadline, "%d-%m-%Y").date()
    days_left = (due - today).days
    if days_left < 0:
        return f"⚠ OVERDUE by {-days_left} day(s)"
    elif days_left == 0:
        return "Due today"
    else:
        return f"{days_left} day(s) left"

# Display result as a table
def print_table(task_list):
    table_data = []
    today = datetime.today().date()

    for number, task in enumerate(task_list, start=1):
        mark = "[ ✔ ]" if task['status'] == "completed" else "[ X ]"
        status_text = get_status_text(task['deadline'], task['status'], today)

        table_data.append([
            number,
            mark,
            task['title'],
            task['description'],
            task['deadline'],
            task['priority'],
            status_text
        ])

    headers = ["No.", "Done", "Title", "Description", "Deadline", "Priority", "Status"]
    print(tabulate(table_data, headers=headers, tablefmt="fancy_grid"))

def get_summary_text(tasks, today):
    total = len(tasks)
    completed = 0
    overdue = 0

    for task in tasks:
        if task['status'] == "completed":
            completed += 1
        else:
            due = datetime.strptime(task['deadline'], "%d-%m-%Y").date()
            if due < today:
                overdue += 1

    pending = total - completed
    return f"Total: {total} | Pending: {pending} | Completed: {completed} | Overdue: {overdue}"

# A function to view the tasks
def view_tasks(tasks):
    if len(tasks) == 0:
        print("ℹ No tasks yet. Choose 1 to add one.")
        return
    # tasks.sort() will call task_sort_key on every task and reorders the list.
    # sorted() is not used as it would make a copy and break the numbering.
    tasks.sort(key=task_sort_key)
    print(get_summary_text(tasks, datetime.today().date()))
    print_table(tasks)

# A function to get the task number
def task_number(tasks):
    if len(tasks) == 0:
        return None
    while True:
        text = input("Task number (Press Enter to cancel): ")
        if text == "":
            return None
        try:
            number = int(text)
        except ValueError:
            print("✘ Please type a number")
            continue
        else:
            if number < 1 or number > len(tasks):
                print("✘ No task with that number")
                continue
        return number - 1

# A function to complete a task
def complete_task(tasks):
    view_tasks(tasks)
    position = task_number(tasks)
    if position is None:
        return
    tasks[position]["status"] = "completed"
    tasks_to_json(tasks, FILENAME)
    print(f"{tasks[position]['title']} completed!")

# A function to delete a task
def delete_task(tasks):
    view_tasks(tasks)
    position = task_number(tasks)
    if position is None:
        return
    removed = tasks.pop(position)
    tasks_to_json(tasks, FILENAME)
    print(f"{removed['title']} deleted!")

# A function to edit a task
def edit_task(tasks):
    view_tasks(tasks)
    position = task_number(tasks)
    if position is None:
        return
    task = tasks[position]
    print("ℹ Press Enter to keep a field unchanged")
    title = input("Title: ").strip()
    if title != "":
        task['title'] = title
    description = input("Description: ").strip()
    if description != "":
        task['description'] = description
    deadline = input("Deadline (dd-mm-yyyy): ").strip()
    if deadline != "":
        if is_valid_deadline(deadline):
            task["deadline"] = deadline
        else:
            print("✘ Invalid date, keeping old deadline")
    priority = input("Priority (high/medium/low): ").strip().lower()
    if priority != "":
        if priority in ("high", "medium", "low"):
            task['priority'] = priority
        else:
            print("✘ Invalid priority, keeping old priority")
    tasks_to_json(tasks, FILENAME)
    print(f"✔ Task {position + 1} updated")

def search_task(tasks):
    if len(tasks) == 0:
        print("ℹ No tasks yet. Choose 1 to add one.")
        return
    tasks.sort(key=task_sort_key)
    keyword = correct_input("Search keyword: ").lower()
    matches = []
    for task in tasks:
        if keyword in f"{task['title']} {task['description']}".lower():
            matches.append(task)
    if not matches:
        print("ℹ No matching tasks found")
        return
    print_table(matches)

# To display based on condition
def filter_task(tasks):
    if len(tasks) == 0:
        print("ℹ No tasks yet. Choose 1 to add one.")
        return
    tasks.sort(key=task_sort_key)
    while True:
        status = input("Pending OR Completed: ").strip().lower()
        if status != "pending" and status != "completed":
            print("✘ Please type pending or completed")
            continue
        else:
            break
    matches = []
    for task in tasks:
        if task['status'] == status:
            matches.append(task)
    if not matches:  # means if matches list is empty
        print("ℹ No matching tasks found")
        return
    print_table(matches)

def main():
    tasks = load_tasks(FILENAME)
    # Taking user input on what to do
    while True:
        print("\n=== TaskForge ===")
        print("1. Add task")
        print("2. View tasks")
        print("3. Mark complete")
        print("4. Edit task")
        print("5. Delete task")
        print("6. Filter tasks")
        print("7. Search tasks")
        print("8. Exit")
        choose = input("Choose (1-8): ")
        if choose == "1":
            add_tasks(tasks)

        elif choose == "2":
            view_tasks(tasks)

        elif choose == "3":
            complete_task(tasks)

        elif choose == "4":
            edit_task(tasks)

        elif choose == "5":
            delete_task(tasks)

        elif choose == "6":
            filter_task(tasks)

        elif choose == "7":
            search_task(tasks)

        elif choose == "8":
            break

        else:
            print("✘ Invalid choice. Please choose 1 to 8")

if __name__ == "__main__":
    main()