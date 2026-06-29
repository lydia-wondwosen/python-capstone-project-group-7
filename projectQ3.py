tasks = []

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        task = input("Task name: ")
        priority = input("Priority (High/Medium/Low): ")

        tasks.append({
            "task": task,
            "priority": priority,
            "completed": False
        })

    elif choice == "2":
        if not tasks:
            print("No tasks.")
        else:
            for i, t in enumerate(tasks, start=1):
                status = "✓" if t["completed"] else "✗"
                print(
                    f"{i}. {t['task']} "
                    f"({t['priority']}) [{status}]"
                )

    elif choice == "3":
        num = int(input("Task number to complete: "))
        if 1 <= num <= len(tasks):
            tasks[num - 1]["completed"] = True

    elif choice == "4":
        num = int(input("Task number to delete: "))
        if 1 <= num <= len(tasks):
            tasks.pop(num - 1)

    elif choice == "5":
        break

completed = sum(1 for t in tasks if t["completed"])
pending = len(tasks) - completed

print("\n===== SUMMARY =====")
print(f"Completed Tasks: {completed}")
print(f"Pending Tasks: {pending}")