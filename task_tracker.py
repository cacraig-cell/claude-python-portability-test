"""Personal Task Tracker

A simple command-line task manager.

- Uses only the Python 3 standard library.
- Saves tasks to "tasks.json" in the same folder as this script.
- Run with:  python task_tracker.py
"""

import json
import os
import sys
from datetime import datetime

# The data file always lives next to this script, wherever the script is.
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(SCRIPT_DIR, "tasks.json")

MENU = """
==============================
     PERSONAL TASK TRACKER
==============================
  1. Add a new task
  2. View all tasks
  3. Mark a task as completed
  4. Delete a task
  5. Exit
------------------------------"""


# ---------------------------------------------------------------------------
# Saving and loading
# ---------------------------------------------------------------------------

def load_tasks():
    """Load tasks from the JSON file. Returns an empty list if none exist."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            raise ValueError("expected a list of tasks")
    except (OSError, ValueError) as error:
        # The file is unreadable or not valid JSON. Keep a copy so no data
        # is lost, then start with an empty list.
        backup = DATA_FILE + ".bak"
        print("Warning: could not read {} ({}).".format(DATA_FILE, error))
        try:
            os.replace(DATA_FILE, backup)
            print("The old file was saved as {}.".format(backup))
        except OSError:
            pass
        print("Starting with an empty task list.")
        return []

    tasks = []
    for item in data:
        if isinstance(item, dict) and isinstance(item.get("title"), str):
            tasks.append({
                "title": item["title"],
                "completed": bool(item.get("completed", False)),
                "created": str(item.get("created", "")),
            })
    return tasks


def save_tasks(tasks):
    """Save tasks to the JSON file. Writes to a temp file first for safety."""
    temp_file = DATA_FILE + ".tmp"
    try:
        with open(temp_file, "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=2, ensure_ascii=False)
        os.replace(temp_file, DATA_FILE)
        return True
    except OSError as error:
        print("Error: could not save tasks ({}).".format(error))
        return False


# ---------------------------------------------------------------------------
# Input helpers
# ---------------------------------------------------------------------------

def ask(prompt):
    """Read a line of input. Returns None if input ends (Ctrl+Z / Ctrl+D)."""
    try:
        return input(prompt).strip()
    except EOFError:
        return None


def ask_task_number(tasks, action):
    """Ask the user to pick a task by number. Returns its index or None."""
    if not tasks:
        print("\nThere are no tasks yet.")
        return None
    show_tasks(tasks)
    answer = ask("\nEnter the task number to {} (or press Enter to cancel): ".format(action))
    if not answer:
        print("Cancelled.")
        return None
    if not answer.isdigit():
        print("Invalid input: please enter a number.")
        return None
    number = int(answer)
    if number < 1 or number > len(tasks):
        print("Invalid number: choose between 1 and {}.".format(len(tasks)))
        return None
    return number - 1


# ---------------------------------------------------------------------------
# Actions
# ---------------------------------------------------------------------------

def show_tasks(tasks):
    """Print all tasks in a numbered list."""
    if not tasks:
        print("\nNo tasks yet. Choose option 1 to add one.")
        return
    done = sum(1 for t in tasks if t["completed"])
    print("\nYour tasks ({} total, {} completed):".format(len(tasks), done))
    for number, task in enumerate(tasks, start=1):
        mark = "[x]" if task["completed"] else "[ ]"
        print("  {:>3}. {} {}".format(number, mark, task["title"]))


def add_task(tasks):
    title = ask("\nEnter the task description: ")
    if not title:
        print("Task description cannot be empty. Nothing was added.")
        return
    tasks.append({
        "title": title,
        "completed": False,
        "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
    })
    if save_tasks(tasks):
        print("Task added: {}".format(title))


def complete_task(tasks):
    index = ask_task_number(tasks, "mark as completed")
    if index is None:
        return
    task = tasks[index]
    if task["completed"]:
        print("Task {} is already completed.".format(index + 1))
        return
    task["completed"] = True
    if save_tasks(tasks):
        print("Marked as completed: {}".format(task["title"]))


def delete_task(tasks):
    index = ask_task_number(tasks, "delete")
    if index is None:
        return
    title = tasks[index]["title"]
    confirm = ask("Delete '{}'? (y/n): ".format(title))
    if confirm is None or confirm.lower() not in ("y", "yes"):
        print("Not deleted.")
        return
    tasks.pop(index)
    if save_tasks(tasks):
        print("Deleted: {}".format(title))


# ---------------------------------------------------------------------------
# Main loop
# ---------------------------------------------------------------------------

def main():
    # Avoid crashes when a console cannot display some characters (for
    # example, emoji on an older Windows code page): show "?" instead.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")

    tasks = load_tasks()
    print("Tasks are saved in: {}".format(DATA_FILE))

    actions = {"1": add_task, "2": show_tasks, "3": complete_task, "4": delete_task}

    while True:
        print(MENU)
        choice = ask("Choose an option (1-5): ")
        if choice is None or choice == "5":
            print("\nGoodbye! Your tasks are saved.")
            break
        action = actions.get(choice)
        if action is None:
            print("Invalid choice '{}'. Please enter a number from 1 to 5.".format(choice))
            continue
        action(tasks)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nExiting. Your tasks are saved.")
        sys.exit(0)
