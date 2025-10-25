import json
import os

TASK_FILE = "tasks.json"

# ========== Load tasks from JSON file ==========
def load_tasks():
    if os.path.exists(TASK_FILE):
        with open(TASK_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    else:
        return []

# ========== Save tasks to JSON file ==========
def save_tasks(tasks):
    with open(TASK_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=4)

# ========== Display tasks ==========
def display_tasks(tasks):
    if not tasks:
        print("📋 No tasks found.")
        return
    print("📋 Your tasks:")
    for i, task in enumerate(tasks, 1):
        status = "✅" if task["done"] else "❌"
        print(f"{i}. {task['title']} [{status}]")

# ========== Main menu ==========
def main():
    tasks = load_tasks()

    while True:
        print("\nAssistant Menu:")
        print("1. Add new task")
        print("2. Display tasks")
        print("3. Mark task as done")
        print("4. Today's reminders")
        print("q. Quit")
        choice = input(">> ").lower()

        if choice == "1":
            title = input("Task title: ")
            tasks.append({"title": title, "done": False})
            save_tasks(tasks)
            print("✅ Task added.")

        elif choice == "2":
            display_tasks(tasks)

        elif choice == "3":
            display_tasks(tasks)
            idx = int(input("Number of task completed: ")) - 1
            if 0 <= idx < len(tasks):
                tasks[idx]["done"] = True
                save_tasks(tasks)
                print("✅ Marked as done.")
            else:
                print("⚠️ Invalid number.")

        elif choice == "4":
            print("🎯 Today's reminders:")
            for task in tasks:
                if not task["done"]:
                    print(f"- {task['title']}")

        elif choice == "q":
            print("👋 Goodbye!")
            break

        else:
            print("⚠️ Invalid choice.")

if __name__ == "__main__":
    main()
