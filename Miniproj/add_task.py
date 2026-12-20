from data import tasks

def add_task():

    title = input("Enter title: ")
    description = input("Enter description: ")

    task = {
        "id": len(tasks) + 1,
        "title": title,
        "description": description,
        "status": "Pending"
    }

    tasks.append(task)

    print("Task added successfully")