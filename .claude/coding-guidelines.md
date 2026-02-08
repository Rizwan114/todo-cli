# Console-Based Todo Application Development Guidelines

Auto-generated from all feature plans. Last updated: 2026-01-27

## Active Technologies

- Python 3.13+
- Standard Library only (no external dependencies)
- Console/CLI interface
- Cross-platform compatible

## Project Structure

```text
specs/
└── 1-console-todo-app/
    ├── spec.md
    ├── plan.md
    ├── data-model.md
    ├── quickstart.md
    └── contracts/
        └── todo-service.yaml
history/
└── prompts/
    └── console-todo-app/
        └── 2-create-todo-app-spec.spec.prompt.md
```

## Commands

- `python todo_app.py` - Start the application
- Menu-driven interface with options: Add, List, Update, Complete, Incomplete, Delete, Help, Exit
- Command-line alternatives: add, list, update, complete, incomplete, delete, help, exit

## Code Style

- Follow Python PEP 8 style guidelines
- Use clear, descriptive variable and function names
- Maintain single responsibility principle for functions and classes
- Write clear comments for complex logic
- Follow KISS (Keep It Simple, Stupid) principle
- Include docstrings for all public functions and classes
- Use type hints where beneficial for clarity

## Recent Changes

- Console-Based Todo Application: Implemented layered architecture (CLI → Service → Model)
- In-memory data storage with no persistence
- Full CRUD operations for todo items with completion status tracking
- Menu-driven interface with command-line alternatives

<!-- MANUAL ADDITIONS START -->
<!-- MANUAL ADDITIONS END -->