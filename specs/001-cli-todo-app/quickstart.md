# Quickstart Guide: CLI Todo Application

## Prerequisites
- Python 3.13 or higher
- UV package manager

## Setup Instructions

### 1. Clone/Initialize Repository
```bash
# Navigate to project directory
cd your-project-directory
```

### 2. Install Dependencies
```bash
# Initialize UV environment
uv init

# Install project dependencies
uv pip install -e .
```

### 3. Run the Application
```bash
# Run the CLI application
python -m todo_app.main
```

## Usage Guide

### Starting the Application
1. Run the application using the command above
2. The main menu will appear with numbered options
3. Follow the on-screen prompts

### Available Commands
1. **Add Task**: Enter a description to create a new todo
2. **View Tasks**: Display all current todos with status
3. **Update Task**: Modify an existing todo's description
4. **Delete Task**: Remove a todo by ID
5. **Mark Complete**: Update a todo's status to completed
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

## Troubleshooting
- If getting "command not found" errors, ensure Python 3.13+ is installed
- If import errors occur, verify all dependencies are installed via UV
- For application errors, check that all required inputs are provided