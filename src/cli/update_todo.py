"""
CLI Function for Updating a Todo

Handles the CLI interaction for updating existing todos.
"""
from src.services.todo_service import TodoService
from src.cli.helpers import validate_positive_integer, format_input, format_success_message, format_error_message


def update_todo_cli(service: TodoService):
    """
    Handle the CLI interaction for updating a todo.

    Args:
        service: TodoService instance to use for updating the todo
    """
    try:
        # Create CLI prompts for todo ID and new details (T050)
        id_input = input("Enter the ID of the todo to update: ").strip()

        # Validate and convert the ID
        try:
            todo_id = validate_positive_integer(id_input)
        except ValueError:
            print(format_error_message(f"'{id_input}' is not a valid positive integer"))
            return

        # Handle case where specified todo ID doesn't exist (T051)
        try:
            # Get the current todo to show current values
            current_todo = service.get_todo_by_id(todo_id)
            print(f"Current todo: {current_todo.title}")
            if current_todo.description:
                print(f"Current description: {current_todo.description}")
        except ValueError as e:
            print(format_error_message(str(e)))
            return

        # Get new title (if user wants to change it)
        new_title_input = input(f"Enter new title (current: '{current_todo.title}', press Enter to keep current): ").strip()
        new_title = new_title_input if new_title_input else None

        # Get new description (if user wants to change it)
        new_desc_input = input(f"Enter new description (current: '{current_todo.description or 'None'}', press Enter to keep current): ").strip()
        new_description = new_desc_input if new_desc_input != "" else None

        # Update the todo
        updated_todo = service.update_todo(todo_id, title=new_title, description=new_description)

        # Display success confirmation after updating todo (T052)
        print(format_success_message(f"Todo {updated_todo.id} updated successfully"))

    except ValueError as e:
        # Handle validation errors
        print(format_error_message(str(e)))
    except Exception as e:
        # Handle any other unexpected errors
        print(format_error_message(f"An unexpected error occurred: {str(e)}"))