---
description: "Task list for in-memory Python console todo application"
---

# Tasks: In-Memory Python Console Todo App

**Input**: Design documents from `/specs/1-in-memory-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Constitution Compliance**: All tasks MUST follow Spec-Driven Development workflow with proper Task IDs and links to speckit.specify and speckit.plan

**Tests**: No explicit tests requested in feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan
- [x] T002 [P] Initialize src/ directory with models/, repositories/, cli/ subdirectories
- [x] T003 [P] Create main.py entry point file

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create Task data model in src/models/task.py using dataclasses
- [x] T005 Create TaskRepository in-memory storage in src/repositories/task_repository.py
- [x] T006 [P] Create custom exception classes for error handling in src/exceptions.py
- [x] T007 Setup CLI argument parsing in src/cli/cli_handler.py

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks with title and optional description to in-memory storage

**Independent Test**: User can run CLI command to add a task with title/description, system stores task in memory with unique ID, user can verify task was added by viewing the list

### Implementation for User Story 1

- [x] T008 [US1] Implement Task model with ID, title, description, completed fields in src/models/task.py
- [x] T009 [US1] Implement add_task method in TaskRepository in src/repositories/task_repository.py
- [x] T010 [US1] Implement add command handler in src/cli/cli_handler.py
- [x] T011 [US1] Integrate add functionality with main.py entry point
- [x] T012 [US1] Add validation for required title field in src/models/task.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Task List (Priority: P1)

**Goal**: Enable users to see all tasks with ID, title, description, and completion status in readable format

**Independent Test**: User can run CLI command to list all tasks, system displays all tasks with ID, title, description, and status in clear format

### Implementation for User Story 2

- [x] T013 [US2] Implement get_all_tasks method in TaskRepository in src/repositories/task_repository.py
- [x] T014 [US2] Implement list command handler in src/cli/cli_handler.py
- [x] T015 [US2] Integrate list functionality with main.py entry point
- [x] T016 [US2] Add proper formatting for task display in src/cli/cli_handler.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Tasks Complete (Priority: P2)

**Goal**: Enable users to mark specific tasks as complete by providing task ID

**Independent Test**: User can run CLI command to mark task as complete by ID, system updates task status to "complete" in memory

### Implementation for User Story 3

- [x] T017 [US3] Implement mark_task_complete method in TaskRepository in src/repositories/task_repository.py
- [x] T018 [US3] Implement mark_task_incomplete method in TaskRepository in src/repositories/task_repository.py
- [x] T019 [US3] Implement complete/incomplete command handlers in src/cli/cli_handler.py
- [x] T020 [US3] Integrate complete functionality with main.py entry point

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Update Task Details (Priority: P3)

**Goal**: Enable users to update title or description of existing tasks by providing ID and new details

**Independent Test**: User can run CLI command to update task details by ID, system updates task in memory with new information

### Implementation for User Story 4

- [x] T021 [US4] Implement update_task method in TaskRepository in src/repositories/task_repository.py
- [x] T022 [US4] Implement update command handler in src/cli/cli_handler.py
- [x] T023 [US4] Integrate update functionality with main.py entry point
- [x] T024 [US4] Add validation for update operations in src/models/task.py

**Checkpoint**: At this point, User Stories 1, 2, 3, AND 4 should all work independently

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P3)

**Goal**: Enable users to remove specific tasks from todo list by providing ID

**Independent Test**: User can run CLI command to delete task by ID, system removes task from memory

### Implementation for User Story 5

- [x] T025 [US5] Implement delete_task method in TaskRepository in src/repositories/task_repository.py
- [x] T026 [US5] Implement delete command handler in src/cli/cli_handler.py
- [x] T027 [US5] Integrate delete functionality with main.py entry point

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T028 [P] Add comprehensive error handling for all operations in src/exceptions.py
- [x] T029 [P] Add input validation for all commands in src/cli/cli_handler.py
- [x] T030 [P] Add proper error messages for invalid operations in src/cli/cli_handler.py
- [x] T031 [P] Add type hints to all functions in all modules
- [x] T032 [P] Add docstrings to all classes and functions
- [x] T033 Run quickstart.md validation to ensure all commands work as expected

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in priority order (P1 → P2 → P3)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Models before services
- Services before CLI handlers
- CLI handlers before main integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Different user stories can be worked on in parallel by different team members
- All tasks in Phase 8 marked [P] can run in parallel

---

## Implementation Strategy

### MVP First (User Stories 1-2 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add tasks)
4. Complete Phase 4: User Story 2 (List tasks)
5. **STOP and VALIDATE**: Test User Stories 1-2 independently
6. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (Add functionality!)
3. Add User Story 2 → Test independently → Deploy/Demo (List functionality!)
4. Add User Story 3 → Test independently → Deploy/Demo (Complete functionality!)
5. Add User Story 4 → Test independently → Deploy/Demo (Update functionality!)
6. Add User Story 5 → Test independently → Deploy/Demo (Delete functionality!)
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence