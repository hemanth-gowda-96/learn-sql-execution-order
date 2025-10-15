"""
SQL Execution Order Concepts Module
Explains the fundamental concepts of SQL execution order
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


def explain_concepts():
    """Explain the core concepts of SQL execution order"""

    # Title
    console.print("\n[bold blue]📚 SQL Execution Order Concepts[/bold blue]\n")

    # Writing order vs Execution order
    console.print("[bold yellow]🖊️  How we WRITE SQL:[/bold yellow]")
    writing_table = Table(show_header=True, header_style="bold green")
    writing_table.add_column("Order", style="cyan", width=8)
    writing_table.add_column("Clause", style="white", width=15)
    writing_table.add_column("Purpose", style="yellow")

    writing_table.add_row("1", "SELECT", "Choose columns to display")
    writing_table.add_row("2", "FROM", "Specify source table(s)")
    writing_table.add_row("3", "JOIN", "Combine multiple tables")
    writing_table.add_row("4", "WHERE", "Filter rows")
    writing_table.add_row("5", "GROUP BY", "Group rows for aggregation")
    writing_table.add_row("6", "HAVING", "Filter groups")
    writing_table.add_row("7", "ORDER BY", "Sort results")

    console.print(writing_table)

    console.print("\n[bold red]⚡ How the ENGINE EXECUTES SQL:[/bold red]")
    execution_table = Table(show_header=True, header_style="bold green")
    execution_table.add_column("Order", style="cyan", width=8)
    execution_table.add_column("Clause", style="white", width=15)
    execution_table.add_column("What Happens", style="yellow")
    execution_table.add_column("Result", style="magenta")

    execution_table.add_row(
        "1", "FROM", "Identify source tables", "Table(s) located")
    execution_table.add_row("2", "JOIN", "Combine tables",
                            "Cartesian product → Filtered")
    execution_table.add_row(
        "3", "WHERE", "Filter individual rows", "Subset of rows")
    execution_table.add_row(
        "4", "GROUP BY", "Group rows", "Row groups created")
    execution_table.add_row("5", "HAVING", "Filter groups", "Subset of groups")
    execution_table.add_row(
        "6", "SELECT", "Choose columns", "Final columns selected")
    execution_table.add_row(
        "7", "ORDER BY", "Sort results", "Sorted final result")

    console.print(execution_table)

    # Why this matters
    why_matters = """
[bold cyan]🤔 Why does execution order matter?[/bold cyan]

[yellow]1. Performance Optimization:[/yellow]
   • Filtering happens BEFORE selection → Less data to process
   • Joins happen early → Reduces dataset size for subsequent operations
   
[yellow]2. Logic Understanding:[/yellow]
   • WHERE filters individual rows, HAVING filters groups
   • You can't use column aliases in WHERE (they don't exist yet!)
   • Aggregate functions work because grouping happens first

[yellow]3. Query Writing:[/yellow]
   • Understanding execution order helps write more efficient queries
   • Helps debug complex queries when they don't work as expected
   • Essential for advanced SQL optimization
    """

    console.print(
        Panel(why_matters, title="Key Insights", border_style="green"))

    # Common mistakes
    mistakes = """
[bold red]❌ Common Mistake:[/bold red]
   
[yellow]1. Assuming SELECT happens first:[/yellow]
   Many developers think the engine processes SELECT first, but it's actually one of the last steps!
    """

    console.print(
        Panel(mistakes, title="Avoid These Pitfall", border_style="red"))

    console.input("\n[dim]Press Enter to continue...[/dim]")


def show_memory_trick():
    """Show a memory trick to remember execution order"""

    memory_trick = """
[bold green]🧠 Memory Trick: "Friendly Jedi Warriors Generate Huge Starships Onboard"[/bold green]

[cyan]F[/cyan]riendly    → [bold]FROM[/bold]
[cyan]J[/cyan]edi       → [bold]JOIN[/bold]  
[cyan]W[/cyan]arriors   → [bold]WHERE[/bold]
[cyan]G[/cyan]enerate   → [bold]GROUP BY[/bold]
[cyan]H[/cyan]uge       → [bold]HAVING[/bold]
[cyan]S[/cyan]tarships  → [bold]SELECT[/bold]
[cyan]O[/cyan]nboard    → [bold]ORDER BY[/bold]

Alternative: "From Joining Where Groups Have Selected Orders"
    """

    console.print(
        Panel(memory_trick, title="Remember the Order", border_style="blue"))


if __name__ == "__main__":
    explain_concepts()
    show_memory_trick()
