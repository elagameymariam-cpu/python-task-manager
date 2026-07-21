import json
import os

TASKS_FILE = "tasks.json"

def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

def main():
    tasks = load_tasks()
    print("--- Simple Task Manager ---")
    print(f"You have {len(tasks)} tasks.")

if __name__ == "__main__":
    main()