from data import tasks


def view_tasks():
    if len(tasks) == 0:
        print("No tasks available")
        return

    for task in tasks:
        print("ID:", task["id"])
        print("Title:", task["title"])
        print("Description:", task["description"])
        print("Status:", task["status"])