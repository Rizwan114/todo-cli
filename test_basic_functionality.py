#!/usr/bin/env python3
"""
Basic functionality test for the Todo Application.
"""

def test_basic_functionality():
    """Test basic functionality of the todo application."""
    print("Testing basic functionality...")

    # Test importing the modules
    try:
        from src.models.todo import Todo
        print("[OK] Successfully imported Todo model")

        from src.services.todo_service import TodoService
        print("[OK] Successfully imported TodoService")

        # Test creating a todo
        todo = Todo(1, "Test todo", "Test description")
        print(f"[OK] Created todo: {todo.title}")

        # Test creating a service
        service = TodoService()
        print("[OK] Created TodoService instance")

        # Test adding a todo through service
        new_todo = service.add_todo("Sample task", "Sample description")
        print(f"[OK] Added todo via service: {new_todo.title}")

        # Test getting all todos
        all_todos = service.get_all_todos()
        print(f"[OK] Retrieved {len(all_todos)} todos from service")

        # Test updating a todo
        updated_todo = service.update_todo(new_todo.id, "Updated task title")
        print(f"[OK] Updated todo to: {updated_todo.title}")

        # Test toggling completion status
        completed_todo = service.toggle_complete(updated_todo.id, True)
        print(f"[OK] Marked todo as complete: {completed_todo.completed}")

        # Test getting todo by ID
        retrieved_todo = service.get_todo_by_id(updated_todo.id)
        print(f"[OK] Retrieved todo by ID: {retrieved_todo.title}")

        # Test deleting a todo
        delete_result = service.delete_todo(updated_todo.id)
        print(f"[OK] Deleted todo: {delete_result}")

        print("\n[SUCCESS] All basic functionality tests passed!")
        return True

    except Exception as e:
        print(f"[ERROR] Error during testing: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = test_basic_functionality()
    if success:
        print("\n[SUCCESS] Basic functionality validation successful!")
    else:
        print("\n[ERROR] Basic functionality validation failed!")
        exit(1)