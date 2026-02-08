# Console-Based Todo Application (Phase I)

A command-line Todo application in Python that operates entirely in memory with no persistent storage. The application provides basic todo management functionality through a menu-driven console interface, demonstrating clean code principles and proper Python project structure.

## Overview

This application implements a simple but complete todo management system that runs entirely in memory. It provides all basic CRUD operations plus the ability to mark todos as complete/incomplete.

## Features

- Add new todos with title and optional description
- View all existing todos with their details
- Update todo titles and descriptions
- Mark todos as complete or incomplete
- Delete todos by ID
- Menu-driven interface for easy navigation

## Architecture

The application follows a layered architecture:
- **CLI Layer**: Handles user input/output and menu navigation
- **Service Layer**: Contains core business logic and manages in-memory storage
- **Model Layer**: Defines the Todo entity and validation rules

## Requirements

- Python 3.13+
- No external dependencies (standard library only)

## Usage

1. Ensure Python 3.13+ is installed on your system
2. Run the application:
   ```bash
   python src/todo_app.py
   ```
3. Follow the menu prompts to interact with your todos

## Commands

- `add` - Add a new todo
- `list` - View all todos
- `update` - Update an existing todo
- `complete` - Mark a todo as complete
- `incomplete` - Mark a todo as incomplete
- `delete` - Delete a todo
- `help` - Show available commands
- `exit` - Quit the application

## Development

This project was generated following the TDD (Test-Driven Development) approach with tests written before implementation. The code follows clean code principles with clear separation of concerns between data, logic, and interface layers.

## Phase I Scope

- In-memory storage only (data is lost when application exits)
- Console-based interface
- No external dependencies
- Full CRUD operations for todo items
- Cross-platform compatibility