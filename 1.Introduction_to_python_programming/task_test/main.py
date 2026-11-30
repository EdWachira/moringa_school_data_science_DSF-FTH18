# Import functions from task_manager.task_utils package
#from task_manager import calculate_progress, view_pending_tasks, mark_task_as_complete, add_task, tasks
from task_manager.task_utils  import calculate_progress, view_pending_tasks, mark_task_as_complete, add_task, tasks
RED = "\033[31m"

# Define the main function
def main():
    while True:
        print("Task Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_task(tasks)
        elif choice =="2":
            mark_task_as_complete(tasks)
        elif choice =="3":
            view_pending_tasks(tasks)
        elif choice =="4":
            calculate_progress(tasks)
        elif choice == "5":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please try again.")
        
if __name__ == "__main__":
    main()
