"""
CLI Function for Adding a Todo

Handles the CLI interaction for adding new todos.
"""
from src.services.todo_service import TodoService
from src.cli.helpers import format_input, format_success_message, format_error_message


def add_todo_cli(service: TodoService):
    """
    Handle the CLI interaction for adding a new todo.

    Args:
        service: TodoService instance to use for adding the todo
    """
    try:
        # Create CLI prompts for title and optional description
        title_input = input("Enter todo title: ").strip()

        # Validate title input (T027: Add error handling for invalid title input)
        if not title_input:
            print(format_error_message("Title cannot be empty"))
            return

        if len(title_input) > 200:
            print(format_error_message("Title must be 200 characters or less"))
            return

        description_input = input("Enter description (optional, press Enter to skip): ").strip()
        description = description_input if description_input else None

        # Call the service to add the todo
        new_todo = service.add_todo(title=title_input, description=description)

        # Display success confirmation with assigned ID after adding todo (T028)
        print(format_success_message(f"Todo added successfully with ID: {new_todo.id}"))

    except ValueError as e:
        # Handle validation errors
        print(format_error_message(str(e)))
    except Exception as e:
        # Handle any other unexpected errors
        print(format_error_message(f"An unexpected error occurred: {str(e)}"))