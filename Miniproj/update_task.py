from data import tasks

def update_task():

    task_id = int(input("Enter task ID: "))

    if task_id > 0:

        for task in tasks:

            if task["id"] == task_id:

                task["title"] = input("Enter new title: ")
                task["description"] = input("Enter new description: ")

                print("Task updated")
                

        print("Task Not Found")

    else:
        print("Invalid Task ID")