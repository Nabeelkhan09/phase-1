"""
Implementation of the TodoService interface.
"""
from typing import List, Optional
from todo_app.models.todo import Todo
from todo_app.repositories.todo_repository import TodoRepository
from todo_app.services.todo_service import TodoService


class TodoServiceImpl(TodoService):
    """
    Implementation of TodoService that manages business logic and validations.
    """

    def __init__(self, repository: TodoRepository):
        """
        Initialize the service with a repository.

        Args:
            repository: The repository to use for data operations
        """
        self.repository = repository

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
        if not description.strip():
            raise ValueError("Todo description cannot be empty")

        # Create a new todo with placeholder ID (will be assigned in repository)
        new_todo = Todo(id=0, description=description.strip(), completed=False)
        return self.repository.add(new_todo)

    def list_todos(self) -> List[Todo]:
        """
        Retrieve all todos in the system.

        Returns:
            List of all Todo objects currently in the system
        """
        return self.repository.get_all()

    def get_todo(self, todo_id: int) -> Optional[Todo]:
        """
        Retrieve a specific todo by ID.

        Args:
            todo_id: The ID of the todo to retrieve

        Returns:
            The Todo object if found, None otherwise
        """
        return self.repository.get_by_id(todo_id)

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
        if not description.strip():
            raise ValueError("Todo description cannot be empty")

        return self.repository.update(todo_id, description.strip())

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo by ID.

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            True if deletion successful, False if todo not found
        """
        return self.repository.delete(todo_id)

    def complete_todo(self, todo_id: int) -> bool:
        """
        Mark a todo as completed.

        Args:
            todo_id: The ID of the todo to mark complete

        Returns:
            True if completion successful, False if todo not found
        """
        return self.repository.mark_complete(todo_id)