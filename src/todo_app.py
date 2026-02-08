#!/usr/bin/env python3
"""
Console-Based Todo Application (Phase I)

A command-line Todo application that operates entirely in memory with no persistent storage.
Provides basic todo management functionality through a menu-driven console interface.
"""

from src.cli.menu import run_menu_loop


def main():
    """Main entry point for the application."""
    print("Welcome to the Console-Based Todo Application!")
    print("Type 'help' for available commands or 'exit' to quit.\n")

    run_menu_loop()


if __name__ == "__main__":
    main()