# Service Contracts: CLI Todo Application

## Service: TodoService

### Interface Definition

```python
from typing import List, Optional
from dataclasses import dataclass

@dataclass
class Todo:
    id: int
    description: str
    completed: bool

class TodoServiceInterface:
    """
    Defines the contract for the Todo service layer
    """

    def add_todo(self, description: str) -> Todo:
        """
        Add a new todo with the given description

        Args:
            description: Text description of the todo

        Returns:
            Todo: The created Todo object with assigned ID

        Raises:
            ValueError: If description is empty
        """
        pass

    def list_todos(self) -> List[Todo]:
        """
        Retrieve all todos in the system

        Returns:
            List[Todo]: All todos currently in the system
        """
        pass

    def get_todo(self, todo_id: int) -> Optional[Todo]:
        """
        Retrieve a specific todo by ID

        Args:
            todo_id: The ID of the todo to retrieve

        Returns:
            Todo: The todo if found, None otherwise
        """
        pass

    def update_todo(self, todo_id: int, description: str) -> bool:
        """
        Update the description of an existing todo

        Args:
            todo_id: The ID of the todo to update
            description: The new description

        Returns:
            bool: True if update successful, False if todo not found

        Raises:
            ValueError: If description is empty
        """
        pass

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo by ID

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            bool: True if deletion successful, False if todo not found
        """
        pass

    def complete_todo(self, todo_id: int) -> bool:
        """
        Mark a todo as completed

        Args:
            todo_id: The ID of the todo to mark complete

        Returns:
            bool: True if completion successful, False if todo not found
        """
        pass
```

## Service Implementation Contract

### TodoServiceImpl Class
- Implements all methods defined in TodoServiceInterface
- Manages interaction with TodoRepository
- Performs business logic and validations
- Handles error cases appropriately

### Business Rules
1. **ID Assignment**: IDs must be auto-incremented and unique
2. **Description Validation**: Descriptions must not be empty
3. **Existence Validation**: Operations on non-existent todos return False/error
4. **Immutable ID**: Todo IDs cannot be changed after creation
5. **Status Updates**: Only completion status can be changed via dedicated method

### Error Handling Contract
- Invalid inputs raise ValueError with descriptive messages
- Operations on non-existent todos return False (not found)
- All exceptions are properly handled and logged if needed