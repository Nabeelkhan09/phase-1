"""
In-memory implementation of the TodoRepository interface.
"""
from typing import List, Optional, Dict
from todo_app.models.todo import Todo
from todo_app.repositories.todo_repository import TodoRepository


class InMemoryTodoRepository(TodoRepository):
    """
    In-memory implementation of TodoRepository using a dictionary for storage.
    """

    def __init__(self):
        """
        Initialize the repository with an empty storage and ID counter.
        """
        self._todos: Dict[int, Todo] = {}
        self._next_id = 1

    def add(self, todo: Todo) -> Todo:
        """
        Add a new todo to the repository.

        Args:
            todo: The Todo object to add

        Returns:
            The added Todo object
        """
        # Assign the next available ID to the todo
        todo.id = self._next_id
        self._todos[self._next_id] = todo
        self._next_id += 1
        return todo

    def get_all(self) -> List[Todo]:
        """
        Get all todos from the repository.

        Returns:
            List of all Todo objects
        """
        return list(self._todos.values())

    def get_by_id(self, id: int) -> Optional[Todo]:
        """
        Get a todo by its ID.

        Args:
            id: The ID of the todo to retrieve

        Returns:
            The Todo object if found, None otherwise
        """
        return self._todos.get(id)

    def update(self, id: int, description: str) -> bool:
        """
        Update the description of an existing todo.

        Args:
            id: The ID of the todo to update
            description: The new description

        Returns:
            True if update was successful, False if todo not found
        """
        if id in self._todos:
            self._todos[id].description = description
            return True
        return False

    def delete(self, id: int) -> bool:
        """
        Delete a todo by ID.

        Args:
            id: The ID of the todo to delete

        Returns:
            True if deletion was successful, False if todo not found
        """
        if id in self._todos:
            del self._todos[id]
            return True
        return False

    def mark_complete(self, id: int) -> bool:
        """
        Mark a todo as complete.

        Args:
            id: The ID of the todo to mark complete

        Returns:
            True if operation was successful, False if todo not found
        """
        if id in self._todos:
            self._todos[id].completed = True
            return True
        return False