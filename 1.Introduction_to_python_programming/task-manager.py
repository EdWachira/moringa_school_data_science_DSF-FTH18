#tak-manager
def add_task(tasks):
    """Add a new task with a title and description."""
    title = input("Enter task title: ").strip()
    if not title:
        print("Error: Title cannot be empty.")
        return
    
    description = input("Enter task description: ").strip()
    
    task = {
        "title": title,
        "description": description,
        "completed": False
    }
    tasks.append(task)
    print(f"Task '{title}' added successfully!")

def view_pending_tasks(tasks):
    """Display all pending tasks."""
    pending = [t for t in tasks if not t["completed"]]
    if not pending:
        print("No pending tasks!")
        return
    
    print("\n--- Pending Tasks ---")
    for index, task in enumerate(pending, start=1):
        print(f"{index}. {task['title']} - {task['description']}")

def mark_task_complete(tasks):
    """Mark a pending task as complete."""
    pending = [t for t in tasks if not t["completed"]]
    if not pending:
        print("No tasks to mark as complete!")
        return
    
    print("\n--- Pending Tasks ---")
    for index, task in enumerate(pending, start=1):
        print(f"{index}. {task['title']}")
        
    try:
        choice = int(input("Enter the number of the task to mark complete: "))
        if 1 <= choice <= len(pending):
            target_task = pending[choice - 1]
            target_task["completed"] = True
            print(f"Task '{target_task['title']}' marked as complete!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Error: Please enter a valid number.")

def track_progress(tasks):
    """Display overall completion progress."""
    total = len(tasks)
    if total == 0:
        print("No tasks available to track progress.")
        return
    
    completed = sum(1 for t in tasks if t["completed"])
    percentage = (completed / total) * 100
    
    print(f"\n--- Progress Tracker ---")
    print(f"Total tasks: {total}")
    print(f"Completed: {completed}")
    print(f"Pending: {total - completed}")
    print(f"Progress: {percentage:.2f}% completed")

def main():
    """Run the main application loop."""
    tasks = []
    while True:
        print("\n=== Task Manager Menu ===")
        print("1. Add Task")
        print("2. View Pending Tasks")
        print("3. Mark Task as Complete")
        print("4. Track Progress")
        print("5. Exit")
        
        choice = input("Choose an option (1-5): ").strip()
        
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_pending_tasks(tasks)
        elif choice == "3":
            mark_task_complete(tasks)
        elif choice == "4":
            track_progress(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please choose a number between 1 and 5.")

if __name__ == "__main__":
    main()