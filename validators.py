import re

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_password(password):
    """Validate password strength"""
    if len(password) < 6:
        return False, "Password must be at least 6 characters"
    if len(password) > 50:
        return False, "Password must be less than 50 characters"
    return True, "Password is valid"

def validate_username(username):
    """Validate username"""
    if len(username) < 3:
        return False, "Username must be at least 3 characters"
    if len(username) > 50:
        return False, "Username must be less than 50 characters"
    if not re.match(r'^[a-zA-Z0-9_]+$', username):
        return False, "Username can only contain letters, numbers, and underscores"
    return True, "Username is valid"

def validate_task_data(data):
    """Validate task data"""
    errors = []
    
    if not data.get('title'):
        errors.append("Title is required")
    elif len(data['title']) > 200:
        errors.append("Title must be less than 200 characters")
    
    if 'priority' in data:
        if not isinstance(data['priority'], int) or data['priority'] not in [1, 2, 3]:
            errors.append("Priority must be 1, 2, or 3")
    
    if 'completed' in data and not isinstance(data['completed'], bool):
        errors.append("Completed must be true or false")
    
    return errors