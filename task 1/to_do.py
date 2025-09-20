# To-Do List Application (Command-Line)

tasks = []

def show_menu():
    print("\n===== TO-DO LIST MENU =====")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Mark Task as Done")
    print("4. Delete Task")
    print("5. Exit")

def view_tasks():
    if not tasks:
        print("\nNo tasks found! 🎉")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            status = "✔️ Done" if task['done'] else "❌ Pending"
            print(f"{i}. {task['title']} [{status}]")

def add_task():
    title = input("\nEnter task: ")
    tasks.append({"title": title, "done": False})
    print("✅ Task added!")

def mark_done():
    view_tasks()
    if tasks:
        try:
            num = int(input("\nEnter task number to mark as done: "))
            if 1 <= num <= len(tasks):
                tasks[num-1]['done'] = True
                print("👍 Task marked as done!")
            else:
                print("⚠️ Invalid task number")
        except ValueError:
            print("⚠️ Please enter a valid number")

def delete_task():
    view_tasks()
    if tasks:
        try:
            num = int(input("\nEnter task number to delete: "))
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num-1)
                print(f"🗑️ Deleted task: {removed['title']}")
            else:
                print("⚠️ Invalid task number")
        except ValueError:
            print("⚠️ Please enter a valid number")

# Main program loop
while True:
    show_menu()
    choice = input("\nEnter your choice: ")

    if choice == "1":
        view_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        mark_done()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("\n👋 Exiting To-Do List. Goodbye!")
        break
    else:
        print("⚠️ Invalid choice! Please select again.")
