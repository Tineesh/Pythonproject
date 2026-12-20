from data import tasks

def complete_task():

    try:
        task_id = int(input("Enter task ID: "))
    except ValueError:
        print("Invalid ID")
        

    for task in tasks:

        if task["id"] == task_id:
            task["status"] = "Completed"

            print("Task completed")
           

    print("Task not found")