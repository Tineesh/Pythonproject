from add_task import add_task
from view_task import view_tasks
from update_task import update_task
from delete_task import delete_task
from complete_task import complete_task
from pending_task import pending_tasks




def main():

    while True:

        print("\n===== TODO APPLICATION =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Complete Task")
        print("6. Pending Tasks")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()
       



        

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            update_task()

        elif choice == "4":
            delete_task()

        elif choice == "5":
            complete_task()

        elif choice == "6":
            pending_tasks()

        elif choice == "7":
            print("Thank you!")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()