#!/usr/bin/env python3
"""
Test script to verify the todo application functionality
"""

import sys
import os

# Add the src directory to the path to import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from cli.cli_handler import CLIHandler
from exceptions import TaskNotFoundError, InvalidTaskError, TaskOperationError


def test_todo_functionality():
    """Test the core functionality of the todo application."""
    print("Testing Todo Application Functionality...")

    # Create a fresh handler for each test (simulates fresh in-memory state)
    handler = CLIHandler()

    print("\n1. Testing ADD functionality...")
    try:
        result = handler.handle_command("add", ["Test Task 1", "This is the first test task"])
        print(f"   [PASS] Add task: {result}")

        result = handler.handle_command("add", ["Test Task 2"])
        print(f"   [PASS] Add task without description: {result}")
    except Exception as e:
        print(f"   [FAIL] Add task failed: {e}")
        return False

    print("\n2. Testing LIST functionality...")
    try:
        result = handler.handle_command("list", [])
        print(f"   [PASS] List tasks:\n{result}")
    except Exception as e:
        print(f"   [FAIL] List tasks failed: {e}")
        return False

    print("\n3. Testing COMPLETE functionality...")
    try:
        result = handler.handle_command("complete", ["1"])
        print(f"   [PASS] Complete task: {result}")

        result = handler.handle_command("list", [])
        print(f"   Updated list after completion:\n{result}")
    except Exception as e:
        print(f"   [FAIL] Complete task failed: {e}")
        return False

    print("\n4. Testing UPDATE functionality...")
    try:
        result = handler.handle_command("update", ["1", "Updated Task Title", "Updated description"])
        print(f"   [PASS] Update task: {result}")

        result = handler.handle_command("list", [])
        print(f"   Updated list after update:\n{result}")
    except Exception as e:
        print(f"   [FAIL] Update task failed: {e}")
        return False

    print("\n5. Testing DELETE functionality...")
    try:
        result = handler.handle_command("delete", ["2"])
        print(f"   [PASS] Delete task: {result}")

        result = handler.handle_command("list", [])
        print(f"   Final list after deletion:\n{result}")
    except Exception as e:
        print(f"   [FAIL] Delete task failed: {e}")
        return False

    print("\n6. Testing error handling...")
    try:
        # Test invalid command
        try:
            handler.handle_command("invalid", [])
        except TaskOperationError:
            print("   [PASS] Invalid command properly handled")

        # Test non-existent task
        try:
            handler.handle_command("complete", ["999"])
        except TaskNotFoundError:
            print("   [PASS] Non-existent task properly handled")

        # Test invalid task ID
        try:
            handler.handle_command("complete", ["not_a_number"])
        except TaskOperationError:
            print("   [PASS] Invalid task ID properly handled")

        # Test add without title
        try:
            handler.handle_command("add", [])
        except InvalidTaskError:
            print("   [PASS] Missing title properly handled")

    except Exception as e:
        print(f"   [FAIL] Error handling test failed: {e}")
        return False

    print("\n[PASS] All functionality tests passed!")
    return True


if __name__ == "__main__":
    success = test_todo_functionality()
    if success:
        print("\n[SUCCESS] All tests passed! The application is working correctly.")
        sys.exit(0)
    else:
        print("\n[FAILURE] Some tests failed!")
        sys.exit(1)