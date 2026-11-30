from datetime import datetime
#import validate_task_title from .task_utils
from .validation import validate_task_title, validate_task_description, validate_due_date

# Import validation functions

# Define tasks list
tasks = []

# Implement add_task function
def add_task(tasks):
    """Add a new task with a title and description."""
    title = input("Enter task title: ").strip()
    #validate_task_title(title)
    if not title:
       validate_task_title(title)
       #print("Error: Title cannot be empty.")
       return
    
    description = input("Enter task description: ").strip()

    if not description:
       validate_task_description(description)
       #print("Description: Title cannot be empty.")
       return

    due_date = input("Enter a date (YYYY-MM-DD): ")

    if not due_date:
       validate_due_date(due_date)
       #print("Error: Title cannot be empty.")
       return    

    task = {"title": title,
        "description": description, 
        "due_date": due_date,
        "completed": False
    }
    tasks.append(task)
    print("Task added successfully!")
    
# Implement mark_task_as_complete function
def mark_task_as_complete(tasks):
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
            print("Task marked as complete!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Error: Please enter a valid number.")
    
# Implement view_pending_tasks function
def view_pending_tasks(tasks):
    """Display all pending tasks."""
    pending = [t for t in tasks if not t["completed"]]
    if not pending:
        print("No pending tasks!")
        return
    
    print("\n--- Pending Tasks ---")
    for index, task in enumerate(pending, start=1):
        print(f"{index}. {task['title']} - {task['description']} - {task['due_date']}")

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    """Display overall completion progress."""
    total = len(tasks)
    if total == 0:
        print("No tasks available to track progress.")
        return
    
    completed = sum(1 for t in tasks if t["completed"])
    percentage = (completed / total) * 100
    
    #print(f"\n--- Progress Tracker ---")
    #print(f"Total tasks: {total}")
    #print(f"Completed: {completed}")
    #print(f"Pending: {total - completed}")
    print(f"{percentage:.1f}")
    #print(f"Progress: {percentage:.2f}% completed")
    #print(f"{percentage:.1f}")