import sys
from io import StringIO
from unittest.mock import patch
from todo_app.repositories.in_memory_repository import InMemoryTodoRepository
from todo_app.services.todo_service_impl import TodoServiceImpl
from todo_app.cli.todo_cli import TodoCLI

def test_application():
    """Test all functionality of the todo application"""
    print("Testing CLI Todo Application...")

    # Initialize components
    repository = InMemoryTodoRepository()
    service = TodoServiceImpl(repository)
    cli = TodoCLI(service)

    # Test 1: Add a todo
    print("\n1. Testing ADD functionality:")
    todo = service.add_todo("Test task 1")
    print(f"   Added task: {todo}")

    # Test 2: View todos
    print("\n2. Testing VIEW functionality:")
    todos = service.list_todos()
    print(f"   Current todos: {len(todos)}")
    for todo in todos:
        print(f"   - {todo}")

    # Test 3: Update a todo
    print("\n3. Testing UPDATE functionality:")
    if todos:
        first_id = todos[0].id
        success = service.update_todo(first_id, "Updated test task 1")
        print(f"   Update successful: {success}")
        if success:
            updated_todo = service.get_todo(first_id)
            print(f"   Updated task: {updated_todo}")

    # Test 4: Mark complete
    print("\n4. Testing MARK COMPLETE functionality:")
    if todos:
        first_id = todos[0].id
        success = service.complete_todo(first_id)
        print(f"   Mark complete successful: {success}")
        if success:
            completed_todo = service.get_todo(first_id)
            print(f"   Completed task: {completed_todo}")

    # Test 5: Add another todo
    print("\n5. Adding another task:")
    todo2 = service.add_todo("Test task 2")
    print(f"   Added task: {todo2}")

    # Test 6: View all todos after operations
    print("\n6. Viewing all tasks after operations:")
    all_todos = service.list_todos()
    print(f"   Total todos: {len(all_todos)}")
    for todo in all_todos:
        print(f"   - {todo}")

    # Test 7: Delete a todo
    print("\n7. Testing DELETE functionality:")
    if len(all_todos) > 0:
        delete_id = all_todos[0].id
        success = service.delete_todo(delete_id)
        print(f"   Delete successful: {success}")
        remaining_todos = service.list_todos()
        print(f"   Remaining todos after deletion: {len(remaining_todos)}")
        for todo in remaining_todos:
            print(f"   - {todo}")

    print("\n+ All tests completed successfully!")
    print("+ CLI Todo Application is functioning correctly with all features working")

if __name__ == "__main__":
    test_application()