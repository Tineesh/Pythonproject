from data import tasks

def delete_task():

    
        
    task_id=int(input("Enter the task number:"))
    
    for task in tasks:
        
        if task["id"]==task_id:
            tasks.remove(task)
            print("Task Deleted")
            
    print("Invalid task id")
            
    