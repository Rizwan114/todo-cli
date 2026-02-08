"""
CLI Function for Deleting a Todo

Handles the CLI interaction for deleting a todo.
"""
from src.services.todo_service import TodoService
from src.cli.helpers import validate_positive_integer, format_success_message, format_error_message


def delete_todo_cli(service: TodoService):
    """
    Handle the CLI interaction for deleting a todo.

    Args:
        service: TodoService instance to use for deleting the todo
    """
    try:
        # Create CLI prompts for todo ID input (T069)
        id_input = input("Enter the ID of the todo to delete: ").strip()

        # Validate and convert the ID
        try:
            todo_id = validate_positive_integer(id_input)
        except ValueError:
            print(format_error_message(f"'{id_input}' is not a valid positive integer"))
            return

        # Handle case where specified todo ID doesn't exist (T070)
        success = service.delete_todo(todo_id)

        if success:
            # Display success confirmation after deletion (T071)
            print(format_success_message(f"Todo {todo_id} deleted successfully"))
        else:
            print(format_error_message(f"No todo found with ID {todo_id}"))

    except Exception as e:
        # Handle any other unexpected errors
        print(format_error_message(f"An unexpected error occurred: {str(e)}"))