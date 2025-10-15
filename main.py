#!/usr/bin/env python3
"""
SQL Execution Order Interactive Learning Tool
"""
import sys

from rich.console import Console
from rich.panel import Panel

from src.quiz import run_quiz
from src.visualizer import demonstrate_execution_order
from src.examples import run_practical_examples
from src.concepts import explain_concepts


console = Console()


def print_welcome():
    """Display welcome message and project overview"""

    welcome_text = """
[bold green]Welcome to the Interactive SQL Execution Order Learning Tool![/bold green]

[yellow]🎯 The Challenge:[/yellow]
We write SQL clauses in this order: SELECT → FROM → JOIN → WHERE → GROUP BY → HAVING → ORDER BY
But the database engine executes them in a DIFFERENT order!

[yellow]🔍 What you'll learn:[/yellow]
• The correct execution order: FROM → JOIN → WHERE → GROUP BY → HAVING → SELECT → ORDER BY
• Why this order matters for performance
• How to apply this knowledge to write better queries

[yellow]🚀 Available modules:[/yellow]
1. Basic Concepts - Understand the fundamentals
2. Interactive Quiz - Test your knowledge  
3. Visual Demo - See execution step-by-step
4. Practical Examples - Real-world scenarios
5. Exit

Choose an option to get started!
    """

    panel = Panel(
        welcome_text, title="SQL Execution Order Learning Tool", border_style="blue")
    console.print(panel)


def main_menu():
    """Display main menu and handle user choices"""
    while True:
        print_welcome()

        try:
            choice = console.input(
                "\n[bold cyan]Enter your choice (1-5): [/bold cyan]")

            if choice == "1":
                explain_concepts()
            elif choice == "2":
                run_quiz()
            elif choice == "3":
                demonstrate_execution_order()
            elif choice == "4":
                run_practical_examples()
            elif choice == "5":
                console.print(
                    "\n[bold green]Thank you for learning about SQL execution order! 🎓[/bold green]")
                break
            else:
                console.print(
                    "[bold red]Invalid choice! Please enter 1-5.[/bold red]")

        except KeyboardInterrupt:
            console.print(
                "\n\n[bold yellow]Goodbye! Keep practicing SQL! 👋[/bold yellow]")
            break
        except Exception as e:
            console.print(f"[bold red]An error occurred: {e}[/bold red]")


if __name__ == "__main__":
    try:
        main_menu()
    except Exception as e:
        console.print(f"[bold red]Fatal error: {e}[/bold red]")
        sys.exit(1)
