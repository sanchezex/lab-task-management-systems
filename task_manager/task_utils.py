from datetime import datetime
# Import validation functions
from .validation import validate_task_title, validate_task_description, validate_due_date


# Define tasks list
tasks = []


# Implement add_task function
def add_task(title, description, due_date):
    """
    Add a new task to the task list.
    
    Args:
        title: The title of the task
        description: The description of the task
        due_date: The due date of the task (format: YYYY-MM-DD)
        
    Returns:
        bool: True if task was added successfully, False otherwise
    """
    # Validate title
    is_valid_title, title_error = validate_task_title(title)
    if not is_valid_title:
        print(f"Error: {title_error}")
        return False
    
    # Validate description
    is_valid_desc, desc_error = validate_task_description(description)
    if not is_valid_desc:
        print(f"Error: {desc_error}")
        return False
    
    # Validate due date
    is_valid_date, date_error = validate_due_date(due_date)
    if not is_valid_date:
        print(f"Error: {date_error}")
        return False
    
    # Create task dictionary
    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False
    }
    
    # Add task to the list
    tasks.append(task)
    print("Task added successfully!")
    return True


# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks_list=None):
    """
    Mark a task as complete.
    
    Args:
        index: The index of the task to mark as complete
        tasks_list: Optional list of tasks (defaults to global tasks)
        
    Returns:
        bool: True if task was marked as complete, False otherwise
    """
    if tasks_list is None:
        tasks_list = tasks
    
    # Check if index is valid
    if index < 0 or index >= len(tasks_list):
        print("Error: Invalid task index.")
        return False
    
    # Check if task is already completed
    if tasks_list[index]["completed"]:
        print("Error: Task is already completed.")
        return False
    
    # Mark task as complete
    tasks_list[index]["completed"] = True
    print("Task marked as complete!")
    return True


# Implement view_pending_tasks function
def view_pending_tasks(tasks_list=None):
    """
    View all pending (incomplete) tasks.
    
    Args:
        tasks_list: Optional list of tasks (defaults to global tasks)
        
    Returns:
        list: List of pending tasks
    """
    if tasks_list is None:
        tasks_list = tasks
    
    pending_tasks = [task for task in tasks_list if not task["completed"]]
    
    if not pending_tasks:
        print("No pending tasks.")
    else:
        print("\nPending Tasks:")
        print("-" * 60)
        for i, task in enumerate(tasks_list):
            if not task["completed"]:
                print(f"Index: {tasks_list.index(task)}")
                print(f"Title: {task['title']}")
                print(f"Description: {task['description']}")
                print(f"Due Date: {task['due_date']}")
                print("-" * 60)
    
    return pending_tasks


# Implement calculate_progress function
def calculate_progress(tasks_list=None):
    """
    Calculate and return the progress (percentage of completed tasks).
    
    Args:
        tasks_list: Optional list of tasks (defaults to global tasks)
        
    Returns:
        tuple: (completed_count, total_count, progress_percentage)
    """
    if tasks_list is None:
        tasks_list = tasks
    
    total_tasks = len(tasks_list)
    completed_tasks = sum(1 for task in tasks_list if task["completed"])
    
    if total_tasks == 0:
        progress = 0
    else:
        progress = (completed_tasks / total_tasks) * 100
    
    return completed_tasks, total_tasks, progress

