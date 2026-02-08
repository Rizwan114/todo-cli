"""
CLI Function for Listing Todos

Handles the CLI interaction for viewing all todos.
"""
from src.services.todo_service import TodoService
from src.cli.helpers import format_todo_display, format_error_message


def list_todos_cli(service: TodoService):
    """
    Handle the CLI interaction for listing all todos.

    Args:
        service: TodoService instance to use for retrieving todos
    """
    try:
        # Get all todos from the service
        todos = service.get_all_todos()

        # Format display to show ID, title, completion status, and description (T039)
        if not todos:
            # Handle case where no todos exist with appropriate message (T040)
            print("No todos found.")
        else:
            # Display all todos sorted by ID in ascending order for consistent display (T036)
            print("\n--- Your Todos ---")
            for todo in todos:
                print(format_todo_display(todo))
            print("--- End of List ---\n")

    except Exception as e:
        # Handle any unexpected errors
        print(format_error_message(f"An unexpected error occurred while listing todos: {str(e)}"))