"""
CLI interface for the Todo application.
"""
import sys
from typing import Optional
from todo_app.services.todo_service import TodoService


class TodoCLI:
    """
    Command-line interface for interacting with the Todo application.
    """

    def __init__(self, service: TodoService):
        """
        Initialize the CLI with a TodoService.

        Args:
            service: The service to use for business operations
        """
        self.service = service

    def display_menu(self):
        """
        Display the main menu options.
        """
        print("\n" + "="*40)
        print("CLI Todo Application")
        print("="*40)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Exit")
        print("-"*40)

    def handle_add(self):
        """
        Handle the add todo functionality.
        """
        try:
            description = input("Enter task description: ").strip()
            if not description:
                print("\nTask description cannot be empty.")
                return

            todo = self.service.add_todo(description)
            print(f"\nTask added successfully! ID: {todo.id}")
        except ValueError as e:
            print(f"\nError: {e}")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled.")
        except EOFError:
            print("\n\nOperation cancelled.")

    def handle_view(self):
        """
        Handle the view todos functionality.
        """
        todos = self.service.list_todos()
        if not todos:
            print("\nNo tasks found.")
        else:
            print("\nCurrent Tasks:")
            for todo in todos:
                print(todo)

    def handle_update(self):
        """
        Handle the update todo functionality.
        """
        try:
            if not self.service.list_todos():
                print("\nNo tasks to update.")
                return

            task_id_str = input("Enter task ID to update: ").strip()
            if not task_id_str:
                print("\nTask ID cannot be empty.")
                return

            try:
                task_id = int(task_id_str)
            except ValueError:
                print("\nInvalid task ID. Please enter a number.")
                return

            # Check if task exists before proceeding
            if not self.service.get_todo(task_id):
                print(f"\nTask with ID {task_id} not found.")
                return

            new_description = input(f"Enter new description for task {task_id}: ").strip()
            if not new_description:
                print("\nTask description cannot be empty.")
                return

            success = self.service.update_todo(task_id, new_description)
            if success:
                print(f"\nTask {task_id} updated successfully.")
            else:
                print(f"\nTask with ID {task_id} not found.")
        except ValueError as e:
            print(f"\nError: {e}")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled.")
        except EOFError:
            print("\n\nOperation cancelled.")

    def handle_delete(self):
        """
        Handle the delete todo functionality.
        """
        try:
            if not self.service.list_todos():
                print("\nNo tasks to delete.")
                return

            task_id_str = input("Enter task ID to delete: ").strip()
            if not task_id_str:
                print("\nTask ID cannot be empty.")
                return

            try:
                task_id = int(task_id_str)
            except ValueError:
                print("\nInvalid task ID. Please enter a number.")
                return

            success = self.service.delete_todo(task_id)
            if success:
                print(f"\nTask {task_id} deleted successfully.")
            else:
                print(f"\nTask with ID {task_id} not found.")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled.")
        except EOFError:
            print("\n\nOperation cancelled.")

    def handle_complete(self):
        """
        Handle the mark todo complete functionality.
        """
        try:
            if not self.service.list_todos():
                print("\nNo tasks to mark complete.")
                return

            task_id_str = input("Enter task ID to mark complete: ").strip()
            if not task_id_str:
                print("\nTask ID cannot be empty.")
                return

            try:
                task_id = int(task_id_str)
            except ValueError:
                print("\nInvalid task ID. Please enter a number.")
                return

            success = self.service.complete_todo(task_id)
            if success:
                print(f"\nTask {task_id} marked as complete.")
            else:
                print(f"\nTask with ID {task_id} not found.")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled.")
        except EOFError:
            print("\n\nOperation cancelled.")

    def run_main_loop(self):
        """
        Run the main application loop.
        """
        print("Welcome to the CLI Todo Application!")

        while True:
            self.display_menu()

            try:
                choice = input("Select an option (1-6): ").strip()

                if choice == "1":
                    self.handle_add()
                elif choice == "2":
                    self.handle_view()
                elif choice == "3":
                    self.handle_update()
                elif choice == "4":
                    self.handle_delete()
                elif choice == "5":
                    self.handle_complete()
                elif choice == "6":
                    print("\nThank you for using the CLI Todo Application!")
                    break
                else:
                    print("\nInvalid option. Please select 1-6.")
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                sys.exit(0)
            except EOFError:
                print("\n\nGoodbye!")
                sys.exit(0)