"""
Main CLI Menu

Implements the main menu system for the todo application.
"""
from src.services.todo_service import TodoService
from src.cli.add_todo import add_todo_cli
from src.cli.list_todos import list_todos_cli
from src.cli.update_todo import update_todo_cli
from src.cli.mark_complete import mark_complete_cli, mark_incomplete_cli
from src.cli.delete_todo import delete_todo_cli
from src.cli.helpers import format_error_message


def run_menu_loop():
    """
    Run the main menu loop for the application.
    """
    # Initialize the service
    service = TodoService()

    while True:
        try:
            # Display menu options (T075)
            print("\n--- Todo Application Menu ---")
            print("1. Add Todo")
            print("2. List Todos")
            print("3. Update Todo")
            print("4. Mark Todo Complete")
            print("5. Mark Todo Incomplete")
            print("6. Delete Todo")
            print("7. Help")
            print("8. Exit")
            print("-----------------------------")

            # Get user choice
            choice = input("Select an option (1-8): ").strip()

            # Implement menu navigation and command parsing (T076)
            if choice == "1":
                add_todo_cli(service)
            elif choice == "2":
                list_todos_cli(service)
            elif choice == "3":
                update_todo_cli(service)
            elif choice == "4":
                mark_complete_cli(service)
            elif choice == "5":
                mark_incomplete_cli(service)
            elif choice == "6":
                delete_todo_cli(service)
            elif choice == "7":
                # Add help command to display available options (T077)
                show_help()
            elif choice == "8":
                # Add exit command to quit application gracefully (T078)
                print("Thank you for using the Todo Application. Goodbye!")
                break
            else:
                # Implement error handling for invalid menu selections (T079)
                print(format_error_message("Invalid selection. Please choose a number between 1 and 8."))

        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\n\nReceived interrupt signal. Exiting...")
            break
        except Exception as e:
            # Handle any other unexpected errors
            print(format_error_message(f"An unexpected error occurred: {str(e)}"))


def show_help():
    """
    Display help information with available commands.
    """
    print("\n--- Help Information ---")
    print("1. Add Todo: Create a new todo item with title and optional description")
    print("2. List Todos: View all existing todos with ID, title, status, and description")
    print("3. Update Todo: Modify the title and/or description of an existing todo")
    print("4. Mark Todo Complete: Change a todo's status to complete")
    print("5. Mark Todo Incomplete: Change a todo's status to incomplete")
    print("6. Delete Todo: Remove a todo by its ID")
    print("7. Help: Show this help information")
    print("8. Exit: Quit the application")
    print("------------------------")


# Additional helper functions for input validation and formatting (T080, T081)
def get_validated_input(prompt: str, validator_func=None):
    """
    Get input from user with optional validation.

    Args:
        prompt: The prompt to display to the user
        validator_func: Optional function to validate the input

    Returns:
        The validated input
    """
    while True:
        user_input = input(prompt).strip()

        if validator_func:
            try:
                return validator_func(user_input)
            except ValueError as e:
                print(format_error_message(str(e)))
        else:
            return user_input