from data import tasks

def pending_tasks():

    found = False

    for task in tasks:

        if task["status"] == "Pending":
            print(task)
            found = True

    if not found:
        print("No pending tasks")