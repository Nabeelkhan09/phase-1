"""
TodoService interface defining the contract for todo business operations.
"""
from abc import ABC, abstractmethod
from typing import List, Optional
from todo_app.models.todo import Todo


class TodoService(ABC):
    """
    Abstract interface for todo service operations.
    """

    @abstractmethod
    def add_todo(self, description: str) -> Todo:
        """
        Add a new todo with the given description.

        Args:
            description: Text description of the todo

        Returns:
            The created Todo object with assigned ID

        Raises:
            ValueError: If description is empty
        """
        pass

    @abstractmethod
    def list_todos(self) -> List[Todo]:
        """
        Retrieve all todos in the system.

        Returns:
            List of all Todo objects currently in the system
        """
        pass

    @abstractmethod
    def get_todo(self, todo_id: int) -> Optional[Todo]:
        """
        Retrieve a specific todo by ID.

        Args:
            todo_id: The ID of the todo to retrieve

        Returns:
            The Todo object if found, None otherwise
        """
        pass

    @abstractmethod
    def update_todo(self, todo_id: int, description: str) -> bool:
        """
        Update the description of an existing todo.

        Args:
            todo_id: The ID of the todo to update
            description: The new description

        Returns:
            True if update successful, False if todo not found

        Raises:
            ValueError: If description is empty
        """
        pass

    @abstractmethod
    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo by ID.

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            True if deletion successful, False if todo not found
        """
        pass

    @abstractmethod
    def complete_todo(self, todo_id: int) -> bool:
        """
        Mark a todo as completed.

        Args:
            todo_id: The ID of the todo to mark complete

        Returns:
            True if completion successful, False if todo not found
        """
        pass