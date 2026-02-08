"""
Todo Service

Contains core business logic and manages in-memory storage of todos.
"""
from datetime import datetime
from typing import List, Optional
from src.models.todo import Todo


class TodoService:
    """
    Service class for managing todos with CRUD operations.

    Uses in-memory dictionary for O(1) lookup performance based on ID.
    """

    def __init__(self):
        """Initialize the TodoService with an empty in-memory storage."""
        self._todos = {}  # Dictionary with ID as key and Todo object as value
        self._next_id = 1  # Counter for generating unique IDs

    def add_todo(self, title: str, description: Optional[str] = None) -> Todo:
        """
        Create a new todo with auto-generated ID.

        Args:
            title: Text description of the todo (1-200 characters)
            description: Optional additional details (max 1000 characters)

        Returns:
            Todo: The newly created Todo object

        Raises:
            ValueError: If title validation fails
        """
        # Validate title requirements (1-200 characters)
        if not isinstance(title, str) or len(title.strip()) == 0:
            raise ValueError("Title must be a non-empty string")
        if len(title) > 200:
            raise ValueError("Title must be between 1 and 200 characters")

        # Generate unique ID
        todo_id = self._generate_next_id()

        # Create new todo with auto-generated ID, default completion status (False), and current timestamp
        new_todo = Todo(
            id=todo_id,
            title=title,
            description=description,
            completed=False,
            created_time=datetime.now()
        )

        # Add to in-memory storage
        self._todos[todo_id] = new_todo

        return new_todo

    def get_all_todos(self) -> List[Todo]:
        """
        Return all todos sorted by ID in ascending order.

        Returns:
            List[Todo]: All todos in the system, sorted by ID
        """
        # Return all todos sorted by ID in ascending order
        return sorted(list(self._todos.values()), key=lambda todo: todo.id)

    def get_todo_by_id(self, todo_id: int) -> Todo:
        """
        Retrieve a specific todo by its ID.

        Args:
            todo_id: The ID of the todo to retrieve

        Returns:
            Todo: The todo with the specified ID

        Raises:
            ValueError: If no todo exists with the specified ID
        """
        if todo_id not in self._todos:
            raise ValueError(f"No todo found with ID {todo_id}")

        return self._todos[todo_id]

    def update_todo(self, todo_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Todo:
        """
        Update an existing todo's title and/or description.

        Args:
            todo_id: The ID of the todo to update
            title: New title for the todo (optional)
            description: New description for the todo (optional)

        Returns:
            Todo: The updated Todo object

        Raises:
            ValueError: If no todo exists with the specified ID or if title validation fails
        """
        # Validate that the todo exists
        if todo_id not in self._todos:
            raise ValueError(f"No todo found with ID {todo_id}")

        # Get the existing todo
        todo = self._todos[todo_id]

        # Update title if provided
        if title is not None:
            # Validate title requirements (1-200 characters)
            if not isinstance(title, str) or len(title.strip()) == 0:
                raise ValueError("Title must be a non-empty string")
            if len(title) > 200:
                raise ValueError("Title must be between 1 and 200 characters")
            todo.title = title

        # Update description if provided
        if description is not None:
            # Allow description to be None or a string up to 1000 characters
            if description is not None and len(description) > 1000:
                raise ValueError("Description must not exceed 1000 characters")
            todo.description = description

        # Return the updated todo
        return todo

    def toggle_complete(self, todo_id: int, completed: bool) -> Todo:
        """
        Toggle the completion status of a todo.

        Args:
            todo_id: The ID of the todo to update
            completed: The new completion status

        Returns:
            Todo: The updated Todo object with new completion status

        Raises:
            ValueError: If no todo exists with the specified ID
        """
        # Validate that the todo exists
        if todo_id not in self._todos:
            raise ValueError(f"No todo found with ID {todo_id}")

        # Get the existing todo
        todo = self._todos[todo_id]

        # Update completion status
        todo.completed = completed

        # Return the updated todo
        return todo

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo by its ID.

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            bool: True if deletion was successful, False if todo did not exist
        """
        if todo_id in self._todos:
            del self._todos[todo_id]
            return True
        return False

    def _generate_next_id(self) -> int:
        """
        Generate the next unique ID for a new todo.

        Returns:
            int: The next available unique ID
        """
        current_id = self._next_id
        self._next_id += 1
        return current_id