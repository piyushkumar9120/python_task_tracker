tasks = []
FILE_NAME = "tasks.txt"
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            for line in file:
                task_name, status = line.strip().split("|")
                tasks.append({"task": task_name, "status": status})
def save_tasks():
    with open(FILE_NAME, "w") as file:
        for item in tasks:
            file.write(f"{item['task']}|{item['status']}\n")

def show_menu():
    print("\n--- student Task Manager---")
    print("1. Add Task")
    print("2. view Tasks")
    print("3. Mark Task as Done")
    print("4. Exit")

def  add_task():
    task_name = input("Enter the task name:")
    tasks.append({"task": task_name, "status": "pending"})
    print("Task added successfully")

def view_tasks():
    print("\n--- your Task---")
    if not task:
        print("no task found")
    for index, item in enumerate(task):
        print(f"{index + 1 } . {item['task']} - [{item['status']}]")

def mark_done():
    view_tasks()
    if not tasks:
        return

    try:
        task_num = int(input("Enter the task number to mark as done:"))
        if 1 <= task_num<= len(task):
            tasks[task_num - 1]['status'] = "done"
            print("Task marked as Done!")
        else:
            print("Invalid task number")
    except ValueError:
        print("please enter a valid number")

while True:
    show_menu()
    choice = input("choose an option(1-4)")

    if choice == '1':
        add_task()
    elif choice == '2':
        view_task()
    elif choice == '3':
        mark_done()
    elif choice == '4':
        save_tasks()
        print("data saved. goodbye")
        break
    else:
        print("Invalid choice, please try again")