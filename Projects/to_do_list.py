tasks = []

def add_task():
    task = input("Task: ")
    deadline = input("Deadline (YYYY-MM-DD): ")
    priority = input("Priority (Low/Medium/High): ")
    category = input("Category/Project Tag: ")
    tasks.append({"task": task, "deadline": deadline, "priority": priority, "category": category})
    print("Task added.")

def view_tasks():
    for i, t in enumerate(tasks, 1):
        print(f"{i}. {t['task']} | {t['deadline']} | {t['priority']} | {t['category']}")

def filter_by_category():
    cat = input("Enter category to filter: ")
    for t in tasks:
        if t["category"].lower() == cat.lower():
            print(f"{t['task']} | {t['deadline']} | {t['priority']}")

while True:
    print("\n1. Add Task\n2. View Tasks\n3. Filter by Category\n4. Exit")
    choice = input("Enter choice: ")
    if choice == '1':
        add_task()
    elif choice == '2':
        view_tasks()
    elif choice == '3':
        filter_by_category()
    elif choice == '4':
        break
