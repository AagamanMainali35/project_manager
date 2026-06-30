def create_user(data):
    """Create a new user."""
    ...


def get_by_id(user_id):
    """Get user by ID."""
    ...


def get_by_email(email):
    """Get user by email."""
    ...


def get_by_username(username):
    """Get user by username."""
    ...


def update_user(user, **data):
    """Update user information."""
    ...


def delete_user(user):
    """Delete a user."""
    ...


def list_users():
    """Get all users."""
    ...


def exists_by_email(email):
    """Check if email exists."""
    ...


def exists_by_username(username):
    """Check if username exists."""
    ...


def get_role(role_name):
    """Get role by name."""
    ...
