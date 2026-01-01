# Data Model: In-Memory Python Console Todo App

## Task Entity

**Name**: Task
**Description**: Represents a single todo item with ID, title, description, and completion status

### Fields
- `id: int` - Auto-generated unique identifier for the task
- `title: str` - Required title of the task (cannot be empty)
- `description: str` - Optional description of the task (can be empty)
- `completed: bool` - Status indicator (default: False)

### Validation Rules
- Title must not be empty or None
- ID must be unique within the application
- ID is auto-generated as sequential integer
- Description can be empty or None

### State Transitions
- `incomplete` (default) → `complete`: When user marks task as complete
- `complete` → `incomplete`: When user marks task as incomplete

## TaskRepository

**Name**: TaskRepository
**Description**: In-memory storage for tasks with CRUD operations

### Methods
- `add_task(title: str, description: str = "") -> Task`: Creates and stores a new task
- `get_all_tasks() -> List[Task]`: Returns all tasks in the repository
- `get_task_by_id(task_id: int) -> Optional[Task]`: Returns specific task or None if not found
- `update_task(task_id: int, title: str = None, description: str = None) -> bool`: Updates task details, returns success status
- `delete_task(task_id: int) -> bool`: Removes task from repository, returns success status
- `mark_task_complete(task_id: int) -> bool`: Marks task as complete, returns success status
- `mark_task_incomplete(task_id: int) -> bool`: Marks task as incomplete, returns success status

### Constraints
- All operations must be thread-safe (though single-threaded for Phase I)
- IDs must remain consistent across operations
- Repository must maintain data integrity

## CLI Command Model

**Name**: CLICommand
**Description**: Represents a command from the user interface

### Fields
- `command: str` - Command type (add, list, update, delete, complete)
- `args: List[str]` - Command arguments (task ID, title, description, etc.)

### Validation Rules
- Command must be one of the valid operations
- Arguments must match the expected format for each command
- Task IDs must be valid integers when required