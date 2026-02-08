"""
CLI Function for Marking a Todo as Complete

Handles the CLI interaction for marking a todo as complete.
"""
from src.services.todo_service import TodoService
from src.cli.helpers import validate_positive_integer, format_success_message, format_error_message


def mark_complete_cli(service: TodoService):
    """
    Handle the CLI interaction for marking a todo as complete.

    Args:
        service: TodoService instance to use for updating the todo
    """
    try:
        # Create CLI prompts for todo ID input (T060)
        id_input = input("Enter the ID of the todo to mark as complete: ").strip()

        # Validate and convert the ID
        try:
            todo_id = validate_positive_integer(id_input)
        except ValueError:
            print(format_error_message(f"'{id_input}' is not a valid positive integer"))
            return

        # Handle case where specified todo ID doesn't exist (T061)
        try:
            updated_todo = service.toggle_complete(todo_id, True)
            # Display success confirmation after status change (T062)
            print(format_success_message(f"Todo {updated_todo.id} marked as complete"))
        except ValueError as e:
            print(format_error_message(str(e)))

    except Exception as e:
        # Handle any other unexpected errors
        print(format_error_message(f"An unexpected error occurred: {str(e)}"))


def mark_incomplete_cli(service: TodoService):
    """
    Handle the CLI interaction for marking a todo as incomplete.

    Args:
        service: TodoService instance to use for updating the todo
    """
    try:
        # Create CLI prompts for todo ID input (T060)
        id_input = input("Enter the ID of the todo to mark as incomplete: ").strip()

        # Validate and convert the ID
        try:
            todo_id = validate_positive_integer(id_input)
        except ValueError:
            print(format_error_message(f"'{id_input}' is not a valid positive integer"))
            return

        # Handle case where specified todo ID doesn't exist (T061)
        try:
            updated_todo = service.toggle_complete(todo_id, False)
            # Display success confirmation after status change (T062)
            print(format_success_message(f"Todo {updated_todo.id} marked as incomplete"))
        except ValueError as e:
            print(format_error_message(str(e)))

    except Exception as e:
        # Handle any other unexpected errors
        print(format_error_message(f"An unexpected error occurred: {str(e)}"))