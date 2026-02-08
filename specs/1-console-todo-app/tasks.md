# Tasks: Console-Based Todo Application (Phase I)

## Feature Overview

Implement a command-line Todo application in Python that operates entirely in memory with no persistent storage. The application will provide basic todo management functionality through a menu-driven console interface, demonstrating clean code principles and proper Python project structure.

## Implementation Strategy

- Follow Test-Driven Development (TDD) approach with tests written before implementation
- Implement in priority order: US1 (Add) → US2 (View) → US3 (Update) → US4 (Complete/Incomplete) → US5 (Delete)
- Build in layered architecture: Model → Service → CLI
- Maintain separation of concerns between data, logic, and interface layers
- Deliver MVP with US1 and US2 completed, then add remaining features incrementally

## Dependencies

- Python 3.13+ runtime environment
- Python standard library only (no external dependencies)

## Phases

### Phase 1: Setup
Initialize project structure and foundational components required by all user stories.

- [X] T001 Create project directory structure with src/ and tests/ folders
- [X] T002 Set up main application entry point in src/todo_app.py
- [X] T003 [P] Create models directory in src/models/
- [X] T004 [P] Create services directory in src/services/
- [X] T005 [P] Create cli directory in src/cli/
- [X] T006 Initialize requirements.txt with Python version specification
- [X] T007 Create README.md with project overview and setup instructions

### Phase 2: Foundational Components
Build blocking prerequisites needed by all user stories.

- [X] T010 Create Todo model class in src/models/todo.py with id, title, description, completed, created_time properties
- [X] T011 Implement Todo model validation rules for title (1-200 chars), description (max 1000 chars), id (positive integer)
- [X] T012 Create TodoService class in src/services/todo_service.py with in-memory storage using dictionary
- [X] T013 Implement TodoService constructor to initialize in-memory storage
- [X] T014 Create CLI helper functions in src/cli/helpers.py for input validation and formatting
- [X] T015 Implement error handling utilities for consistent error messages
- [ ] T016 [P] Write unit tests for Todo model validation in tests/test_todo_model.py
- [ ] T017 [P] Write unit tests for TodoService initialization in tests/test_todo_service.py

### Phase 3: [US1] Add New Todo
Enable users to add new todos with title and optional description.

- [X] T020 [US1] Implement add_todo method in TodoService to create new todo with auto-generated ID
- [X] T021 [US1] Implement validation in add_todo to ensure title meets requirements (1-200 chars)
- [X] T022 [US1] Add auto-generation of unique ID for new todos
- [X] T023 [US1] Set default completion status to False for new todos
- [X] T024 [US1] Set creation timestamp when adding new todos
- [X] T025 [US1] Implement CLI function for add todo in src/cli/add_todo.py
- [X] T026 [US1] Create CLI prompts for title and optional description input
- [X] T027 [US1] Add error handling for invalid title input
- [X] T028 [US1] Display success confirmation with assigned ID after adding todo
- [ ] T029 [US1] [P] Write integration tests for add todo functionality in tests/test_add_todo.py
- [ ] T030 [US1] [P] Write unit tests for add_todo service method in tests/test_todo_service.py

### Phase 4: [US2] View All Todos
Enable users to view all existing todos with their details.

- [X] T035 [US2] Implement get_all_todos method in TodoService to return all todos
- [X] T036 [US2] Sort todos by ID in ascending order for consistent display
- [X] T037 [US2] Implement get_todo_by_id method in TodoService for individual retrieval
- [X] T038 [US2] Implement CLI function for list todos in src/cli/list_todos.py
- [X] T039 [US2] Format display to show ID, title, completion status, and description
- [X] T040 [US2] Handle case where no todos exist with appropriate message
- [ ] T041 [US2] [P] Write integration tests for list todos functionality in tests/test_list_todos.py
- [ ] T042 [US2] [P] Write unit tests for get_all_todos service method in tests/test_todo_service.py

### Phase 5: [US3] Update Existing Todo
Enable users to update title and/or description of existing todos.

- [X] T045 [US3] Implement update_todo method in TodoService to modify existing todo
- [X] T046 [US3] Validate that todo exists before attempting update
- [X] T047 [US3] Preserve original ID during updates
- [X] T048 [US3] Validate updated title meets requirements if provided
- [X] T049 [US3] Implement CLI function for update todo in src/cli/update_todo.py
- [X] T050 [US3] Create CLI prompts for todo ID and new details
- [X] T051 [US3] Handle case where specified todo ID doesn't exist
- [X] T052 [US3] Display success confirmation after updating todo
- [ ] T053 [US3] [P] Write integration tests for update todo functionality in tests/test_update_todo.py
- [ ] T054 [US3] [P] Write unit tests for update_todo service method in tests/test_todo_service.py

### Phase 6: [US4] Mark Todo Complete/Incomplete
Enable users to toggle completion status of todos.

- [X] T055 [US4] Implement toggle_complete method in TodoService to change completion status
- [X] T056 [US4] Validate that todo exists before changing status
- [X] T057 [US4] Implement separate methods for complete and incomplete operations
- [X] T058 [US4] Implement CLI function for mark complete in src/cli/mark_complete.py
- [X] T059 [US4] Implement CLI function for mark incomplete in src/cli/mark_incomplete.py
- [X] T060 [US4] Create CLI prompts for todo ID input
- [X] T061 [US4] Handle case where specified todo ID doesn't exist
- [X] T062 [US4] Display success confirmation after status change
- [ ] T063 [US4] [P] Write integration tests for mark complete/incomplete functionality in tests/test_mark_status.py
- [ ] T064 [US4] [P] Write unit tests for toggle_complete service method in tests/test_todo_service.py

### Phase 7: [US5] Delete Todo
Enable users to delete todos by ID.

- [X] T065 [US5] Implement delete_todo method in TodoService to remove todo from storage
- [X] T066 [US5] Validate that todo exists before attempting deletion
- [X] T067 [US5] Return boolean indicating success/failure of deletion
- [X] T068 [US5] Implement CLI function for delete todo in src/cli/delete_todo.py
- [X] T069 [US5] Create CLI prompts for todo ID input
- [X] T070 [US5] Handle case where specified todo ID doesn't exist
- [X] T071 [US5] Display success confirmation after deletion
- [ ] T072 [US5] [P] Write integration tests for delete todo functionality in tests/test_delete_todo.py
- [ ] T073 [US5] [P] Write unit tests for delete_todo service method in tests/test_todo_service.py

### Phase 8: CLI Integration
Integrate all functionality into cohesive menu-driven interface.

- [X] T075 Create main menu in src/cli/menu.py with all available options
- [X] T076 Implement menu navigation and command parsing
- [X] T077 Add help command to display available options
- [X] T078 Add exit command to quit application gracefully
- [X] T079 Implement error handling for invalid menu selections
- [X] T080 Add input validation and sanitization for all user inputs
- [X] T081 Create consistent formatting for all CLI outputs
- [ ] T082 [P] Write integration tests for CLI menu in tests/test_cli_menu.py
- [ ] T083 [P] Write end-to-end tests for complete user flows in tests/test_e2e.py

### Phase 9: Polish & Cross-Cutting Concerns
Final touches and cross-cutting functionality.

- [X] T085 Implement consistent error messaging across all CLI functions
- [X] T086 Add input sanitization to prevent injection or malformed input
- [X] T087 Improve user experience with better prompts and feedback
- [X] T088 Optimize performance for handling up to 1000 todos
- [ ] T089 Add logging capabilities for debugging (if needed)
- [ ] T090 Conduct final integration testing of all features
- [X] T091 Update README.md with usage instructions
- [X] T092 Create quickstart guide based on implementation
- [ ] T093 Perform code review and refactoring as needed
- [ ] T094 Verify compliance with constitutional principles

## User Story Dependencies

- No dependencies between user stories - each can be implemented independently
- Foundational components (Phase 2) must be completed before any user story
- CLI Integration (Phase 8) depends on completion of all user stories

## Parallel Execution Examples

### For US1 (Add Todo):
- T020, T025 can run in parallel (service + CLI)
- T029, T030 can run in parallel (integration + unit tests)

### For US2 (View Todos):
- T035, T038 can run in parallel (service + CLI)
- T041, T042 can run in parallel (integration + unit tests)

### For US3 (Update Todo):
- T045, T049 can run in parallel (service + CLI)
- T053, T054 can run in parallel (integration + unit tests)

## Independent Test Criteria

### US1 Test Criteria:
- User can successfully add a new todo with title and optional description
- System assigns unique ID and marks as incomplete by default
- System provides confirmation with assigned ID after successful addition
- Validation prevents invalid titles (empty, too long)

### US2 Test Criteria:
- User can view all existing todos with ID, title, completion status, and description
- Todos are displayed in logical order (sorted by ID)
- System shows appropriate message when no todos exist
- Individual todo retrieval by ID works correctly

### US3 Test Criteria:
- User can update title and/or description of existing todo
- Original todo ID is preserved during updates
- System validates that specified todo ID exists before attempting update
- System provides confirmation after successful update

### US4 Test Criteria:
- User can toggle completion status of any todo by ID
- System accepts todo ID as input and validates existence
- System provides confirmation after successful status change
- Error handling works for non-existent todo IDs

### US5 Test Criteria:
- User can delete any todo by ID
- System validates that specified todo ID exists before deletion
- System provides confirmation after successful deletion
- System handles attempts to delete non-existent todos gracefully