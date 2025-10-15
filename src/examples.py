"""
Practical SQL Examples Module
Real-world scenarios demonstrating execution order concepts
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.syntax import Syntax
import pandas as pd

console = Console()


def create_sample_data():
    """Create sample datasets for examples"""

    # Sales data
    sales_data = {
        'order_id': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        'customer_id': [101, 102, 101, 103, 104, 102, 105, 103, 104, 101],
        'product': ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Laptop',
                    'Headphones', 'Tablet', 'Mouse', 'Monitor', 'Keyboard'],
        'amount': [1200, 25, 75, 300, 1200, 150, 500, 25, 300, 75],
        'order_date': ['2023-01-15', '2023-01-16', '2023-01-17', '2023-01-18', '2023-01-19',
                       '2023-01-20', '2023-01-21', '2023-01-22', '2023-01-23', '2023-01-24'],
        'region': ['North', 'South', 'North', 'East', 'West', 'South', 'East', 'East', 'West', 'North']
    }

    # Customer data
    customer_data = {
        'customer_id': [101, 102, 103, 104, 105],
        'name': ['Alice Corp', 'Bob Industries', 'Carol LLC', 'David Ltd', 'Eve Enterprises'],
        'tier': ['Premium', 'Standard', 'Premium', 'Standard', 'Premium'],
        'signup_date': ['2022-06-15', '2022-08-20', '2022-03-10', '2022-11-05', '2022-09-12']
    }

    return pd.DataFrame(sales_data), pd.DataFrame(customer_data)


def example_1_column_alias_error():
    """Example 1: Why you can't use column aliases in WHERE"""

    console.print(
        "\n[bold blue]📝 Example 1: Column Alias in WHERE Clause[/bold blue]\n")

    wrong_query = """
    SELECT 
        customer_id,
        amount * 1.1 AS amount_with_tax
    FROM sales 
    WHERE amount_with_tax > 100;
    """

    correct_query = """
    SELECT 
        customer_id,
        amount * 1.1 AS amount_with_tax
    FROM sales 
    WHERE amount * 1.1 > 100;
    """

    console.print("[red]❌ This query will FAIL:[/red]")
    console.print(Syntax(wrong_query, "sql", theme="monokai"))

    explanation = """
[yellow]Why it fails:[/yellow]
1. FROM executes first → finds 'sales' table
2. WHERE executes second → tries to find 'amount_with_tax' 
3. ERROR! 'amount_with_tax' doesn't exist yet
4. SELECT hasn't run yet to create the alias

[yellow]Execution order:[/yellow] FROM → WHERE → SELECT
[yellow]Problem:[/yellow] WHERE tries to use alias before SELECT creates it
    """

    console.print(Panel(explanation, border_style="red"))

    console.print("\n[green]✅ Correct version:[/green]")
    console.print(Syntax(correct_query, "sql", theme="monokai"))

    console.print(
        "[cyan]Solution: Repeat the calculation in WHERE or use a subquery[/cyan]")


def example_2_where_vs_having():
    """Example 2: Difference between WHERE and HAVING"""

    console.print("\n[bold blue]📝 Example 2: WHERE vs HAVING[/bold blue]\n")

    # Show sample data first
    sales_df, _ = create_sample_data()

    console.print("[yellow]Sample Sales Data:[/yellow]")
    sales_table = Table(show_header=True, header_style="bold green")
    for col in ['customer_id', 'product', 'amount', 'region']:
        sales_table.add_column(col.replace('_', ' ').title())

    for _, row in sales_df.head(5).iterrows():
        sales_table.add_row(
            str(row['customer_id']),
            row['product'],
            f"${row['amount']}",
            row['region']
        )

    console.print(sales_table)

    where_query = """
    SELECT region, COUNT(*) as order_count, SUM(amount) as total_sales
    FROM sales 
    WHERE amount > 100  -- Filters individual rows first
    GROUP BY region;
    """

    having_query = """
    SELECT region, COUNT(*) as order_count, SUM(amount) as total_sales
    FROM sales 
    GROUP BY region
    HAVING SUM(amount) > 500;  -- Filters groups after aggregation
    """

    console.print(
        "\n[cyan]Query with WHERE (filters rows before grouping):[/cyan]")
    console.print(Syntax(where_query, "sql", theme="monokai"))

    # Simulate WHERE execution
    filtered_sales = sales_df[sales_df['amount'] > 100]
    where_result = filtered_sales.groupby('region').agg({
        'order_id': 'count',
        'amount': 'sum'
    }).rename(columns={'order_id': 'order_count', 'amount': 'total_sales'})

    console.print(
        "[dim]Result (WHERE filters rows with amount > 100 first):[/dim]")
    where_table = Table(show_header=True, header_style="bold green")
    where_table.add_column("Region")
    where_table.add_column("Order Count")
    where_table.add_column("Total Sales")

    for region, row in where_result.iterrows():
        where_table.add_row(region, str(
            row['order_count']), f"${row['total_sales']}")

    console.print(where_table)

    console.print(
        "\n[cyan]Query with HAVING (filters groups after aggregation):[/cyan]")
    console.print(Syntax(having_query, "sql", theme="monokai"))

    # Simulate HAVING execution
    all_groups = sales_df.groupby('region').agg({
        'order_id': 'count',
        'amount': 'sum'
    }).rename(columns={'order_id': 'order_count', 'amount': 'total_sales'})

    having_result = all_groups[all_groups['total_sales'] > 500]

    console.print(
        "[dim]Result (HAVING filters groups with total_sales > 500):[/dim]")
    having_table = Table(show_header=True, header_style="bold green")
    having_table.add_column("Region")
    having_table.add_column("Order Count")
    having_table.add_column("Total Sales")

    for region, row in having_result.iterrows():
        having_table.add_row(region, str(
            row['order_count']), f"${row['total_sales']}")

    console.print(having_table)

    comparison = """
[yellow]Key Differences:[/yellow]

[cyan]WHERE:[/cyan]
• Filters individual rows BEFORE grouping
• Cannot use aggregate functions (COUNT, SUM, AVG, etc.)
• Executes early in the process (step 3)

[cyan]HAVING:[/cyan]  
• Filters groups AFTER grouping and aggregation
• CAN use aggregate functions
• Executes later in the process (step 5)
    """

    console.print(Panel(comparison, border_style="blue"))


def example_3_performance_impact():
    """Example 3: How execution order affects performance"""

    console.print(
        "\n[bold blue]📝 Example 3: Performance Impact of Execution Order[/bold blue]\n")

    efficient_query = """
    SELECT c.name, AVG(s.amount) as avg_order
    FROM customers c
    JOIN sales s ON c.customer_id = s.customer_id
    WHERE s.amount > 50           -- Filter early (good!)
    AND c.tier = 'Premium'        -- Filter early (good!)  
    GROUP BY c.name
    HAVING COUNT(*) > 2           -- Filter groups (appropriate)
    ORDER BY avg_order DESC;
    """

    inefficient_query = """
    SELECT c.name, AVG(s.amount) as avg_order
    FROM customers c
    JOIN sales s ON c.customer_id = s.customer_id
    GROUP BY c.name
    HAVING COUNT(*) > 2
    AND AVG(s.amount) > 50        -- Could have been filtered earlier
    ORDER BY avg_order DESC;
    """

    console.print("[green]✅ Efficient Query (filters early):[/green]")
    console.print(Syntax(efficient_query, "sql", theme="monokai"))

    console.print("\n[red]❌ Less Efficient Query (filters late):[/red]")
    console.print(Syntax(inefficient_query, "sql", theme="monokai"))

    performance_explanation = """
[yellow]Why execution order matters for performance:[/yellow]

[green]Efficient approach:[/green]
1. FROM customers + JOIN sales → Get all combinations
2. WHERE filters early → Reduces data size immediately
3. GROUP BY → Works with smaller dataset
4. HAVING → Final group filtering
5. SELECT → Calculate aggregates on filtered data
6. ORDER BY → Sort final small result

[red]Inefficient approach:[/red] 
1. FROM customers + JOIN sales → Get all combinations
2. GROUP BY → Process ALL data (no early filtering)
3. HAVING → Calculate aggregates on ALL data, then filter
4. SELECT → Work with larger intermediate results
5. ORDER BY → Sort potentially larger result set

[cyan]Rule of thumb:[/cyan] Filter as early as possible to reduce data volume!
    """

    console.print(Panel(performance_explanation, border_style="blue"))


def example_4_subquery_execution():
    """Example 4: How subqueries affect execution order"""

    console.print(
        "\n[bold blue]📝 Example 4: Subqueries and Execution Order[/bold blue]\n")

    subquery_example = """
    SELECT * 
    FROM (
        SELECT customer_id, SUM(amount) as total_spent
        FROM sales 
        WHERE amount > 100
        GROUP BY customer_id
        HAVING SUM(amount) > 1000
    ) big_spenders
    WHERE total_spent > 1500
    ORDER BY total_spent DESC;
    """

    console.print("[cyan]Query with Subquery:[/cyan]")
    console.print(Syntax(subquery_example, "sql", theme="monokai"))

    subquery_explanation = """
[yellow]Execution Flow:[/yellow]

[cyan]Step 1: Inner Query Executes First[/cyan]
1. FROM sales
2. WHERE amount > 100 (filter individual sales)
3. GROUP BY customer_id (group by customer)
4. HAVING SUM(amount) > 1000 (filter customer groups)
5. SELECT customer_id, SUM(amount) (create result set)

[cyan]Step 2: Outer Query Executes[/cyan]
1. FROM (subquery result) → treat as temporary table
2. WHERE total_spent > 1500 → filter the subquery results
3. SELECT * → select all columns
4. ORDER BY total_spent DESC → sort final results

[yellow]Key Insight:[/yellow]
Each query level follows the same execution order independently!
    """

    console.print(Panel(subquery_explanation, border_style="green"))


def run_practical_examples():
    """Run all practical examples"""

    intro_text = """
[bold blue]🔧 Practical SQL Execution Order Examples[/bold blue]

Learn through real-world scenarios that demonstrate why execution order matters!

[yellow]Examples covered:[/yellow]
1. Column Alias Errors
2. WHERE vs HAVING 
3. Performance Optimization
4. Subquery Execution
    """

    console.print(Panel(intro_text, border_style="blue"))
    console.input("\n[dim]Press Enter to start with Example 1...[/dim]")

    # Run examples
    example_1_column_alias_error()
    console.input("\n[dim]Press Enter for Example 2...[/dim]")

    example_2_where_vs_having()
    console.input("\n[dim]Press Enter for Example 3...[/dim]")

    example_3_performance_impact()
    console.input("\n[dim]Press Enter for Example 4...[/dim]")

    example_4_subquery_execution()

    # Summary
    summary = """
[bold green]🎓 Key Takeaways[/bold green]

[yellow]1. Execution Order Affects Logic:[/yellow]
   • Can't use SELECT aliases in WHERE
   • WHERE filters rows, HAVING filters groups
   
[yellow]2. Execution Order Affects Performance:[/yellow]  
   • Filter early with WHERE to reduce data volume
   • Avoid unnecessary calculations on large datasets
   
[yellow]3. Each Query Level is Independent:[/yellow]
   • Subqueries follow their own execution order
   • CTEs and derived tables work the same way

[cyan]Remember: FROM → JOIN → WHERE → GROUP BY → HAVING → SELECT → ORDER BY[/cyan]
    """

    console.print(
        Panel(summary, title="Examples Complete", border_style="green"))


if __name__ == "__main__":
    run_practical_examples()
