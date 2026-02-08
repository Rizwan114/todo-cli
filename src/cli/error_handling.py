"""
Error Handling Utilities

Provides consistent error handling across all CLI functions.
"""
import sys
import traceback
from typing import Callable, Any


def handle_error(error: Exception, context: str = "") -> str:
    """
    Handle an error consistently across the application.

    Args:
        error: The exception that occurred
        context: Additional context about where the error occurred

    Returns:
        str: Formatted error message
    """
    error_msg = f"Error{' in ' + context if context else ''}: {str(error)}"

    # Log the error with traceback for debugging if needed
    print(f"DEBUG: {traceback.format_exc()}", file=sys.stderr)

    return error_msg


def safe_execute(func: Callable, *args, **kwargs) -> Any:
    """
    Safely execute a function with error handling.

    Args:
        func: The function to execute
        *args: Positional arguments to pass to the function
        **kwargs: Keyword arguments to pass to the function

    Returns:
        The result of the function execution, or None if an error occurred
    """
    try:
        return func(*args, **kwargs)
    except Exception as e:
        error_msg = handle_error(e, func.__name__)
        print(f"Error: {error_msg}")
        return None


def sanitize_input(user_input: str) -> str:
    """
    Sanitize user input to prevent injection or malformed input.

    Args:
        user_input: The raw user input

    Returns:
        str: Sanitized input
    """
    # Strip leading/trailing whitespace
    sanitized = user_input.strip()

    # Additional sanitization could be added here if needed
    # For now, just ensure it's properly stripped

    return sanitized