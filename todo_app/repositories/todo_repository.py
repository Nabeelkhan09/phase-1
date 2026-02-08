"""
TodoRepository interface defining the contract for todo storage operations.
"""
from abc import ABC, abstractmethod
from typing import List, Optional
from todo_app.models.todo import Todo


class TodoRepository(ABC):
    """
    Abstract interface for todo repository operations.
    """

    @abstractmethod
    def add(self, todo: Todo) -> Todo:
        """
        Add a new todo to the repository.

        Args:
            todo: The Todo object to add

        Returns:
            The added Todo object
        """
        pass

    @abstractmethod
    def get_all(self) -> List[Todo]:
        """
        Get all todos from the repository.

        Returns:
            List of all Todo objects
        """
        pass

    @abstractmethod
    def get_by_id(self, id: int) -> Optional[Todo]:
        """
        Get a todo by its ID.

        Args:
            id: The ID of the todo to retrieve

        Returns:
            The Todo object if found, None otherwise
        """
        pass

    @abstractmethod
    def update(self, id: int, description: str) -> bool:
        """
        Update the description of an existing todo.

        Args:
            id: The ID of the todo to update
            description: The new description

        Returns:
            True if update was successful, False if todo not found
        """
        pass

    @abstractmethod
    def delete(self, id: int) -> bool:
        """
        Delete a todo by ID.

        Args:
            id: The ID of the todo to delete

        Returns:
            True if deletion was successful, False if todo not found
        """
        pass

    @abstractmethod
    def mark_complete(self, id: int) -> bool:
        """
        Mark a todo as complete.

        Args:
            id: The ID of the todo to mark complete

        Returns:
            True if operation was successful, False if todo not found
        """
        pass