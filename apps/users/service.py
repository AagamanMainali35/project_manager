from typing import Dict


class AuthService:
    """
    Service class for handling authentication-related operations.

    This class provides static methods for user authentication workflows
    including login, registration, password reset, and password recovery.
    """

    @staticmethod
    def login_user(payload: Dict):
        """
        Authenticate a user and generate access tokens.

        Args:
            payload (Dict): A dictionary containing login credentials:
                - email (str): The user's email address
                - password (str): The user's password

        Returns:
            ApiResponse: Response object containing authentication tokens and user data

        Raises:
            AuthenticationFailed: If credentials are invalid
            ValidationError: If required fields are missing or invalid

        Example:
            >>> login_data = {
            ...     'email': 'user@example.com',
            ...     'password': 'secure_password123'
            ... }
            >>> response = AuthService.login_user(login_data)
        """
        pass

    @staticmethod
    def register_user(payload: dict):
        """
        Register a new user in the system.

        Creates a new user account with the provided information and
        returns an authentication response with access tokens.

        Args:
            payload (dict): A dictionary containing user registration data:
                - email (str): The user's email address
                - password (str): The user's password
                - username (str): The desired username for the account

        Returns:
            ApiResponse: Response object containing authentication tokens and user data

        Raises:
            IntegrityError: If username or email already exists
            ValidationError: If provided data fails validation
        """
        pass

    @staticmethod
    def reset_user_password():
        """
        Reset a user's password with a new password.

        Typically used when a user is logged in and wants to change
        their password. Requires current password verification.

        Args:
            None

        Returns:
            ApiResponse: Response object indicating success or failure of password reset

        Raises:
            AuthenticationFailed: If current password is incorrect
            ValidationError: If new password doesn't meet requirements

        Example:
            >>> reset_data = {
            ...     'current_password': 'old_password123',
            ...     'new_password': 'new_secure_password456'
            ... }
            >>> response = AuthService.reset_user_password(reset_data)
        """
        pass

    @staticmethod
    def forget_user_password():
        """
        Initiate password recovery process for a user who forgot their password.

        Sends a password reset link or OTP to the user's registered email
        address to allow them to reset their password without being logged in.

        Args:
            None

        Returns:
            ApiResponse: Response object indicating success or failure of password recovery initiation

        Raises:
            ValidationError: If email format is invalid

        Example:
            >>> recovery_data = {
            ...     'email': 'user@example.com'
            ... }
            >>> response = AuthService.forget_user_password(recovery_data)
        """
        pass
