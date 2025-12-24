"""
Login Module
User login system
"""

class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.is_logged_in = False
    
    def __repr__(self):
        return f"User({self.username})"

def login(username, password):
    """Login function"""
    print(f"Attempting to login: {username}")
    if username and password:
        print("Login successful!")
        return True
    return False

def logout(user):
    """Logout function"""
    print(f"Logging out: {user.username}")
    user.is_logged_in = False
    return True

def validate_user(username):
    """Validate username"""
    if len(username) < 3:
        return False, "Username must be at least 3 characters"
    if not username.isalnum():
        return False, "Username must contain only letters and numbers"
    return True, "Valid username"
