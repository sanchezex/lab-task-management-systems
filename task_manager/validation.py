from datetime import datetime


def validate_task_title(title):
    """
    Validate the task title.
    
    Args:
        title: The title to validate
        
    Returns:
        tuple: (is_valid, error_message)
    """
    if not title or not title.strip():
        return False, "Title cannot be empty."
    
    if len(title.strip()) < 3:
        return False, "Title must be at least 3 characters long."
    
    if len(title.strip()) > 100:
        return False, "Title must not exceed 100 characters."
    
    return True, ""


def validate_task_description(description):
    """
    Validate the task description.
    
    Args:
        description: The description to validate
        
    Returns:
        tuple: (is_valid, error_message)
    """
    if not description or not description.strip():
        return False, "Description cannot be empty."
    
    if len(description.strip()) < 5:
        return False, "Description must be at least 5 characters long."
    
    if len(description.strip()) > 500:
        return False, "Description must not exceed 500 characters."
    
    return True, ""


def validate_due_date(due_date):
    """
    Validate the due date.
    
    Args:
        due_date: The due date string to validate (format: YYYY-MM-DD)
        
    Returns:
        tuple: (is_valid, error_message)
    """
    if not due_date or not due_date.strip():
        return False, "Due date cannot be empty."
    
    try:
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
        return True, ""
    except ValueError:
        return False, "Due date must be in the format YYYY-MM-DD."

