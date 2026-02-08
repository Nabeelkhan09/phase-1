"""
Todo data model representing a single todo item.
"""
from dataclasses import dataclass


@dataclass
class Todo:
    """
    Represents a single todo item in the application.

    Attributes:
        id: Unique identifier (auto-incrementing integer)
        description: Text content of the todo item
        completed: Boolean indicating completion status
    """
    id: int
    description: str
    completed: bool = False

    def __str__(self):
        """
        String representation of the Todo with status indicator.
        """
        status = "+" if self.completed else "O"
        return f"{self.id}. [{status}] {self.description}"