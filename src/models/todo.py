"""
Todo Model

Defines the Todo entity with properties and validation rules.
"""
from datetime import datetime
from typing import Optional


class Todo:
    """
    Represents a todo item with id, title, description, completion status, and creation time.

    Attributes:
        id (int): Unique identifier for the todo item
        title (str): Required text description of the todo (1-200 characters)
        description (Optional[str]): Optional additional details about the todo (max 1000 characters)
        completed (bool): Boolean indicating completion status (default: False)
        created_time (datetime): Timestamp of when the todo was created
    """

    def __init__(self, id: int, title: str, description: Optional[str] = None, completed: bool = False, created_time: datetime = None):
        """
        Initialize a Todo instance.

        Args:
            id: Unique identifier for the todo item (positive integer)
            title: Text description of the todo (1-200 characters)
            description: Optional additional details (max 1000 characters)
            completed: Completion status (default: False)
            created_time: Creation timestamp (default: current time)
        """
        self.id = id
        self.title = title
        self.description = description
        self.completed = completed
        self.created_time = created_time if created_time else datetime.now()

        # Validate the todo upon creation
        self.validate()

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str):
        if not isinstance(value, str):
            raise ValueError("Title must be a string")
        if len(value.strip()) == 0:
            raise ValueError("Title cannot be empty or contain only whitespace")
        if len(value) > 200:
            raise ValueError("Title must be between 1 and 200 characters")
        if value != value.strip():  # Check if title begins or ends with whitespace
            raise ValueError("Title should not begin or end with whitespace")
        self._title = value.strip()

    @property
    def description(self) -> Optional[str]:
        return self._description

    @description.setter
    def description(self, value: Optional[str]):
        if value is not None:
            if not isinstance(value, str):
                raise ValueError("Description must be a string or None")
            if len(value) > 1000:
                raise ValueError("Description must not exceed 1000 characters")
            # Trim leading/trailing whitespace
            self._description = value.strip()
        else:
            self._description = value

    @property
    def id(self) -> int:
        return self._id

    @id.setter
    def id(self, value: int):
        if not isinstance(value, int):
            raise ValueError("ID must be an integer")
        if value <= 0:
            raise ValueError("ID must be a positive integer")
        self._id = value

    @property
    def completed(self) -> bool:
        return self._completed

    @completed.setter
    def completed(self, value: bool):
        if not isinstance(value, bool):
            raise ValueError("Completed status must be a boolean")
        self._completed = value

    @property
    def created_time(self) -> datetime:
        return self._created_time

    @created_time.setter
    def created_time(self, value: datetime):
        if not isinstance(value, datetime):
            raise ValueError("Created time must be a datetime object")
        self._created_time = value

    def validate(self):
        """Validate all properties of the todo."""
        # Validation is handled by property setters
        pass

    def __repr__(self):
        """Return string representation of the Todo."""
        return f"Todo(id={self.id}, title='{self.title}', completed={self.completed})"

    def __str__(self):
        """Return human-readable string representation of the Todo."""
        status = "✓" if self.completed else "○"
        desc_str = f"\n  Description: {self.description}" if self.description else ""
        return f"[{status}] {self.id}. {self.title}{desc_str}\n   Created: {self.created_time.strftime('%Y-%m-%d %H:%M:%S')}"