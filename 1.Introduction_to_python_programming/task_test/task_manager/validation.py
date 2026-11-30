from datetime import datetime

def validate_task_title(title):
    if not title:
        print("Error: Title cannot be empty.")
        #return
    
def validate_task_description(description):
    if not description:
        print("Error: Description cannot be empty.")
        #return    
    
def validate_due_date(due_date):
    if not due_date:
        print("Error: Date cannot be empty.")

"""    try:
        dt_object = datetime.strptime(due_date, "%Y-%m-%d")
        # Extract just the date part
        date_object = dt_object.date()
        print("Parsed Date:", date_object)
        return
    except ValueError:
        print("Invalid date format! Please use YYYY-MM-DD.")
    return ValueError"""

"""        try:
        # Parse string to datetime object
            dt_object = datetime.strptime(due_date, "%Y-%m-%d")
    
            # Extract just the date part
            date_object = dt_object.date()
            print("Parsed Date:", date_object)

    
        except ValueError:
            print("Invalid date format! Please use YYYY-MM-DD.")
        return ValueError"""