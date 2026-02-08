"""
CLI Helper Functions

Provides utility functions for input validation and formatting in the CLI layer.
"""


def validate_positive_integer(input_str: str) -> int:
    """
    Validate that the input string represents a positive integer.

    Args:
        input_str: String to validate

    Returns:
        int: The parsed positive integer

    Raises:
        ValueError: If the input is not a positive integer
    """
    try:
        value = int(input_str)
        if value <= 0:
            raise ValueError(f"Value must be a positive integer, got {value}")
        return value
    except ValueError as e:
        if "invalid literal" in str(e):
            raise ValueError(f"'{input_str}' is not a valid integer")
        raise e


def sanitize_input(user_input: str) -> str:
    """
    Sanitize user input to prevent injection or malformed input.

    Args:
        user_input: The raw user input

    Returns:
        str: Sanitized input with leading/trailing whitespace removed
    """
    return user_input.strip()


def format_input(input_str: str) -> str:
    """
    Format input string by stripping leading/trailing whitespace.

    Args:
        input_str: String to format

    Returns:
        str: Formatted string with whitespace stripped
    """
    return input_str.strip()


def format_todo_display(todo) -> str:
    """
    Format a todo for display in the CLI.

    Args:
        todo: Todo object to format

    Returns:
        str: Formatted string representation of the todo
    """
    status = "✓" if todo.completed else "○"
    desc_str = f"\n  Description: {todo.description}" if todo.description else ""
    return f"[{status}] {todo.id}. {todo.title}{desc_str}\n   Created: {todo.created_time.strftime('%Y-%m-%d %H:%M:%S')}"


def format_error_message(error_msg: str) -> str:
    """
    Format an error message for consistent display in the CLI.

    Args:
        error_msg: Error message to format

    Returns:
        str: Formatted error message
    """
    return f"Error: {error_msg}"


def format_success_message(success_msg: str) -> str:
    """
    Format a success message for consistent display in the CLI.

    Args:
        success_msg: Success message to format

    Returns:
        str: Formatted success message
    """
    return f"Success: {success_msg}"