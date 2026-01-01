# Task API Contract

## Overview
This contract defines the expected behavior of the in-memory todo application for all 5 basic operations.

## Add Task Operation
**Command**: `python main.py add "title" "description"`
- **Input**: Title (required), Description (optional)
- **Output**: Success message with assigned task ID
- **Error cases**: Title is empty → Error message
- **Post-condition**: Task exists in memory with unique ID and 'incomplete' status

## List Tasks Operation
**Command**: `python main.py list`
- **Input**: None
- **Output**: Formatted list of all tasks with ID, title, description, and status
- **Error cases**: None (empty list is valid)
- **Post-condition**: All tasks displayed in readable format

## Update Task Operation
**Command**: `python main.py update id "new_title" "new_description"`
- **Input**: Task ID (required), new title (optional), new description (optional)
- **Output**: Success message
- **Error cases**: ID doesn't exist → Error message
- **Post-condition**: Task details updated in memory

## Delete Task Operation
**Command**: `python main.py delete id`
- **Input**: Task ID (required)
- **Output**: Success message
- **Error cases**: ID doesn't exist → Error message
- **Post-condition**: Task removed from memory

## Mark Complete Operation
**Command**: `python main.py complete id`
- **Input**: Task ID (required)
- **Output**: Success message
- **Error cases**: ID doesn't exist → Error message
- **Post-condition**: Task status changed to 'complete'

## Mark Incomplete Operation
**Command**: `python main.py incomplete id`
- **Input**: Task ID (required)
- **Output**: Success message
- **Error cases**: ID doesn't exist → Error message
- **Post-condition**: Task status changed to 'incomplete'