# Data Model: CLI Todo Application

## Entity: Todo

### Attributes
- **id**: `int` (auto-incrementing unique identifier)
  - Generated automatically when new todo is created
  - Sequential numbering starting from 1
  - Immutable once assigned

- **description**: `str` (text content of the todo item)
  - User-provided text describing the task
  - Required field (cannot be empty)
  - Mutable (can be updated)

- **completed**: `bool` (completion status)
  - Indicates whether the task is completed
  - Default value: `False`
  - Mutable (can be toggled between True/False)

### Validations
- **id**: Must be positive integer, auto-generated
- **description**: Must be non-empty string
- **completed**: Must be boolean value

### State Transitions
- **Creation**: `completed = False` (default)
- **Mark Complete**: `completed = True`
- **Mark Incomplete**: `completed = False` (future feature if needed)

## Entity Relationships
- Standalone entity (no relationships in this phase)

## Data Lifecycle
1. **Create**: New todo with auto-assigned ID, provided description, completed=False
2. **Read**: Retrieve single todo by ID or all todos
3. **Update**: Modify description of existing todo by ID
4. **Delete**: Remove todo from storage by ID
5. **Complete**: Update completion status to True by ID