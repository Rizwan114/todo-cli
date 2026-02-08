# Quickstart Guide: Console-Based Todo Application

## Getting Started

### Prerequisites
- Python 3.13+ installed on your system
- Console/terminal access

### Setup
1. Ensure Python 3.13+ is installed:
   ```bash
   python --version
   ```

2. Navigate to the project directory:
   ```bash
   cd path/to/todo_app
   ```

### Running the Application
1. Execute the main application file:
   ```bash
   python src/todo_app.py
   ```

2. The application will start and display the main menu with available options.

## Using the Application

### Main Menu Options
The application provides a menu-driven interface with the following options:

1. **Add Todo** - Create a new todo item
   - Enter title when prompted
   - Optionally add description
   - System assigns unique ID and sets status to incomplete

2. **List Todos** - View all existing todos
   - Displays all todos with ID, title, status, and description
   - Shows message if no todos exist

3. **Update Todo** - Modify an existing todo
   - Enter the todo ID
   - Enter new title (or press Enter to keep current)
   - Enter new description (or press Enter to keep current)

4. **Mark Complete** - Mark a todo as completed
   - Enter the todo ID to mark as complete

5. **Mark Incomplete** - Mark a todo as incomplete
   - Enter the todo ID to mark as incomplete

6. **Delete Todo** - Remove a todo
   - Enter the todo ID to delete permanently

7. **Help** - Show available commands and usage

8. **Exit** - Quit the application

## Example Session
```
Welcome to the Console-Based Todo Application!
Type 'help' for available commands or 'exit' to quit.

--- Todo Application Menu ---
1. Add Todo
2. List Todos
3. Update Todo
4. Mark Todo Complete
5. Mark Todo Incomplete
6. Delete Todo
7. Help
8. Exit
-----------------------------

Select an option (1-8): 1
Enter todo title: Buy groceries
Enter description (optional, press Enter to skip): Milk, bread, eggs
Success: Todo added successfully with ID: 1

Select an option (1-8): 2

--- Your Todos ---
[○] 1. Buy groceries
  Description: Milk, bread, eggs
   Created: 2026-01-27 10:30:15
--- End of List ---

Select an option (1-8): 4
Enter the ID of the todo to mark as complete: 1
Success: Todo 1 marked as complete

Select an option (1-8): 8
Thank you for using the Todo Application. Goodbye!
```

## Troubleshooting
- If getting import errors, ensure all required Python standard library modules are available
- If application crashes, check for invalid input or contact support
- For performance issues with large numbers of todos (>1000), consider restarting the application