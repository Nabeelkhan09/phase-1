"""
Main entry point for the CLI Todo Application.
"""
from todo_app.repositories.in_memory_repository import InMemoryTodoRepository
from todo_app.services.todo_service_impl import TodoServiceImpl
from todo_app.cli.todo_cli import TodoCLI


def main():
    """
    Main function to bootstrap and run the CLI Todo Application.
    """
    # Initialize components
    repository = InMemoryTodoRepository()
    service = TodoServiceImpl(repository)
    cli = TodoCLI(service)

    # Run the main application loop
    cli.run_main_loop()


if __name__ == "__main__":
    main()