# A simple To-Do List app

todo_list = []

def show_menu():
    print("\n📝 TO-DO LIST MENU")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Remove a task")
    print("4. Exit")

while True:
    show_menu()
    choice = input("Choose an option (1-4): ")

    if choice == "1":
        task = input("Enter your task: ")
        todo_list.append(task)
        print("✅ Task added!")

    elif choice == "2":
        if not todo_list:
            print("📭 Your to-do list is empty.")
        else:
            print("\n📋 Your Tasks:")
            for i, task in enumerate(todo_list, start=1):
                print(f"{i}. {task}")

    elif choice == "3":
        if not todo_list:
            print("📭 Nothing to remove, your list is empty.")
        else:
            for i, task in enumerate(todo_list, start=1):
                print(f"{i}. {task}")
            try:
                index = int(input("Enter the task number to remove: "))
                removed = todo_list.pop(index - 1)
                print(f"❌ Removed: {removed}")
            except (ValueError, IndexError):
                print("⚠️ Invalid task number.")

    elif choice == "4":
        print("👋 Goodbye! Have a productive day!")
        break

    else:
        print("❗ Invalid choice. Please enter 1, 2, 3 or 4.")
