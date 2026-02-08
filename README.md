# CLI Todo Application

A command-line interface (CLI) application that allows users to manage a list of tasks stored in-memory. The application provides a clean, intuitive interface for managing your daily tasks.

## Features

- **Add Tasks**: Create new todo items with descriptive text
- **View Tasks**: Display all todos with ID, status (✅/❌), and description
- **Update Tasks**: Edit existing todo descriptions by ID
- **Delete Tasks**: Remove todos from memory using ID
- **Mark Complete**: Update task status to completed by ID
- **In-Memory Storage**: All data stored in memory during runtime (no persistence)

## Requirements

- Python 3.13 or higher
- UV package manager

## Installation

1. Clone the repository
2. Install dependencies using UV:
   ```bash
   uv sync
   ```

   Or if you don't have UV installed, you can create the virtual environment manually:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -e .
   ```

## Usage

Run the application:

```bash
uv run todo-app
```

Or if using virtual environment:

```bash
python -m todo_app.main
```

### Available Commands

1. **Add Task**: Enter a description to create a new todo with auto-assigned ID
2. **View Tasks**: Display all current todos with status indicators
3. **Update Task**: Modify an existing todo's description by providing its ID
4. **Delete Task**: Remove a todo from memory by ID
5. **Mark Complete**: Update a todo's status to completed by ID
6. **Exit**: Quit the application

### Example Workflow

```
Welcome to the CLI Todo Application!

========================================
CLI Todo Application
========================================
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Exit
----------------------------------------
Select an option (1-6): 1
Enter task description: Buy groceries
Task added successfully! ID: 1

Select an option (1-6): 2
Current Tasks:
1. [❌] Buy groceries

Select an option (1-6): 5
Enter task ID to mark complete: 1
Task 1 marked as complete.

Select an option (1-6): 2
Current Tasks:
1. [✅] Buy groceries

Select an option (1-6): 6
Thank you for using the CLI Todo Application!
```

## Architecture

The application follows clean architecture principles with clear separation of concerns:

- **Models**: Data structures (Todo entity)
- **Repositories**: Data storage operations (InMemoryTodoRepository)
- **Services**: Business logic and validations (TodoService)
- **CLI**: User interface components (TodoCLI)
- **Main**: Application entry point and component wiring

## Running Tests

To run the application for testing, use:

```bash
python -m todo_app.main
```

All 5 core features will be available for testing in a single runtime session.