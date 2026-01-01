# Quickstart Guide: In-Memory Python Console Todo App

## Setup

1. Ensure Python 3.13+ is installed on your system
2. Clone or download the repository
3. Navigate to the project directory

## Running the Application

```bash
cd src
python main.py [command] [arguments]
```

## Available Commands

### Add a Task
```bash
python main.py add "Task Title" "Optional Description"
```

### List All Tasks
```bash
python main.py list
```

### Update a Task
```bash
python main.py update 1 "New Title" "New Description"
```

### Mark Task as Complete
```bash
python main.py complete 1
```

### Mark Task as Incomplete
```bash
python main.py incomplete 1
```

### Delete a Task
```bash
python main.py delete 1
```

## Example Usage

```bash
# Add a new task
python main.py add "Buy groceries" "Get milk, bread, and eggs"

# List all tasks
python main.py list

# Mark task #1 as complete
python main.py complete 1

# Update task #2
python main.py update 2 "Updated title" "Updated description"

# Delete task #3
python main.py delete 3
```

## Expected Output

- Success: Clear message indicating the operation was successful
- Error: Descriptive error message explaining what went wrong
- List: Formatted display of all tasks with ID, title, description, and status