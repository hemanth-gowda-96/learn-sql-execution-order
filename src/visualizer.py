"""
SQL Execution Order Visualizer
Demonstrates step-by-step execution with sample data
"""

import time

import pandas as pd
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


class SQLExecutionDemo:
    '''Class to demonstrate SQL execution steps'''

    def __init__(self):
        '''Initialize sample data and query'''

        # Sample employee data
        self.employees_data = {
            'employee_id': [1, 2, 3, 4, 5, 6, 7, 8],
            'name': ['Alice Johnson', 'Bob Smith', 'Carol Davis', 'David Wilson',
                     'Eve Brown', 'Frank Miller', 'Grace Lee', 'Henry Taylor'],
            'department': ['Sales', 'Engineering', 'Sales', 'Engineering',
                           'Marketing', 'Engineering', 'Marketing', 'Sales'],
            'salary': [55000, 75000, 48000, 82000, 52000, 78000, 60000, 45000],
            'hire_date': ['2020-01-15', '2019-03-22', '2021-07-10', '2018-11-05',
                          '2020-09-18', '2019-08-14', '2021-02-28', '2022-01-12']
        }

        # Sample departments data
        self.departments_data = {
            'dept_name': ['Sales', 'Engineering', 'Marketing', 'HR'],
            'manager': ['Alice Johnson', 'David Wilson', 'Grace Lee', 'Sarah Connor'],
            'budget': [150000, 300000, 120000, 80000]
        }

        self.employees_df = pd.DataFrame(self.employees_data)
        self.departments_df = pd.DataFrame(self.departments_data)

        # SQL Query we'll demonstrate
        self.sample_query = """
        SELECT d.dept_name, AVG(e.salary) as avg_salary, COUNT(*) as employee_count
        FROM employees e
        JOIN departments d ON e.department = d.dept_name  
        WHERE e.salary > 50000
        GROUP BY d.dept_name
        HAVING COUNT(*) > 1
        ORDER BY avg_salary DESC
        """

    def show_sample_data(self):
        """Display the sample data we'll be working with"""

        console.print("\n[bold blue]📊 Sample Data[/bold blue]\n")

        # Employees table
        console.print("[yellow]Employees Table:[/yellow]")
        emp_table = Table(show_header=True, header_style="bold green")
        for col in self.employees_df.columns:
            emp_table.add_column(col.replace('_', ' ').title())

        for _, row in self.employees_df.iterrows():
            emp_table.add_row(*[str(val) for val in row])

        console.print(emp_table)

        console.print("\n[yellow]Departments Table:[/yellow]")
        dept_table = Table(show_header=True, header_style="bold green")
        for col in self.departments_df.columns:
            dept_table.add_column(col.replace('_', ' ').title())

        for _, row in self.departments_df.iterrows():
            dept_table.add_row(*[str(val) for val in row])

        console.print(dept_table)

    def show_query(self):
        """Display the SQL query we'll be executing"""

        query_panel = Panel(
            self.sample_query,
            title="Sample SQL Query",
            border_style="cyan"
        )
        console.print(query_panel)

    def step_1_from(self):
        """Step 1: FROM clause execution"""

        console.print("\n[bold cyan]Step 1: FROM employees e[/bold cyan]")
        console.print(
            "[yellow]→ Database engine identifies the source table(s)[/yellow]")

        time.sleep(1)

        result_text = f"""
[green]✓ Found 'employees' table with {len(self.employees_df)} rows[/green]
[dim]The engine loads the table structure and prepares to access the data.[/dim]
        """
        console.print(Panel(result_text, border_style="green"))

        return self.employees_df.copy()

    def step_2_join(self, current_data):
        """Step 2: JOIN execution"""

        console.print(
            "\n[bold cyan]Step 2: JOIN departments d ON e.department = d.dept_name[/bold cyan]")
        console.print(
            "[yellow]→ Combines tables based on join condition[/yellow]")

        time.sleep(1)

        # Perform the join
        joined_data = current_data.merge(
            self.departments_df,
            left_on='department',
            right_on='dept_name',
            how='inner'
        )

        result_text = f"""
[green]✓ Joined employees with departments[/green]
[dim]Original employees: {len(current_data)} rows[/dim]
[dim]After JOIN: {len(joined_data)} rows[/dim]
[dim]Join condition: e.department = d.dept_name[/dim]
        """
        console.print(Panel(result_text, border_style="green"))

        # Show sample of joined data
        console.print("[dim]Sample of joined data:[/dim]")
        sample_table = Table(show_header=True, header_style="bold green")
        sample_cols = ['name', 'department', 'salary', 'manager', 'budget']
        for col in sample_cols:
            sample_table.add_column(col.title())

        for _, row in joined_data.head(3).iterrows():
            sample_table.add_row(*[str(row[col]) for col in sample_cols])

        console.print(sample_table)

        return joined_data

    def step_3_where(self, current_data):
        """Step 3: WHERE clause execution"""

        console.print(
            "\n[bold cyan]Step 3: WHERE e.salary > 50000[/bold cyan]")
        console.print(
            "[yellow]→ Filters individual rows based on conditions[/yellow]")

        time.sleep(1)

        # Apply WHERE filter
        filtered_data = current_data[current_data['salary'] > 50000].copy()

        result_text = f"""
[green]✓ Applied WHERE filter: salary > 50000[/green]
[dim]Before filter: {len(current_data)} rows[/dim]
[dim]After filter: {len(filtered_data)} rows[/dim]
[dim]Rows removed: {len(current_data) - len(filtered_data)}[/dim]
        """
        console.print(Panel(result_text, border_style="green"))

        # Show which employees were kept
        kept_employees = filtered_data['name'].tolist()
        console.print(
            f"[dim]Employees kept: {', '.join(kept_employees)}[/dim]")

        return filtered_data

    def step_4_group_by(self, current_data):
        """Step 4: GROUP BY execution"""

        console.print("\n[bold cyan]Step 4: GROUP BY d.dept_name[/bold cyan]")
        console.print("[yellow]→ Groups rows for aggregation[/yellow]")

        time.sleep(1)

        # Show grouping
        grouped = current_data.groupby('dept_name')

        result_text = f"""
[green]✓ Grouped rows by department[/green]
[dim]Number of groups: {len(grouped)}[/dim]
        """
        console.print(Panel(result_text, border_style="green"))

        # Show groups
        console.print("[dim]Groups created:[/dim]")
        for name, group in grouped:
            employees_in_group = group['name'].tolist()
            console.print(
                f"[cyan]{name}:[/cyan] {', '.join(employees_in_group)} ({len(group)} employees)")

        return grouped

    def step_5_having(self, grouped_data):
        """Step 5: HAVING clause execution"""

        console.print("\n[bold cyan]Step 5: HAVING COUNT(*) > 1[/bold cyan]")
        console.print(
            "[yellow]→ Filters groups based on aggregate conditions[/yellow]")

        time.sleep(1)

        # Apply HAVING filter
        filtered_groups = {}
        for name, group in grouped_data:
            if len(group) > 1:  # COUNT(*) > 1
                filtered_groups[name] = group

        result_text = f"""
[green]✓ Applied HAVING filter: COUNT(*) > 1[/green]
[dim]Groups before HAVING: {len(grouped_data)}[/dim]
[dim]Groups after HAVING: {len(filtered_groups)}[/dim]
        """
        console.print(Panel(result_text, border_style="green"))

        # Show which groups survived
        console.print("[dim]Groups that passed HAVING condition:[/dim]")
        for name, group in filtered_groups.items():
            console.print(f"[cyan]{name}:[/cyan] {len(group)} employees")

        return filtered_groups

    def step_6_select(self, filtered_groups):
        """Step 6: SELECT execution"""

        console.print(
            "\n[bold cyan]Step 6: SELECT d.dept_name, AVG(e.salary), COUNT(*)[/bold cyan]")
        console.print(
            "[yellow]→ Calculates aggregates and selects columns to return[/yellow]")

        time.sleep(1)

        # Calculate aggregates
        result_data = []
        for name, group in filtered_groups.items():
            avg_salary = group['salary'].mean()
            employee_count = len(group)
            result_data.append({
                'dept_name': name,
                'avg_salary': avg_salary,
                'employee_count': employee_count
            })

        result_df = pd.DataFrame(result_data)

        result_text = f"""
[green]✓ Selected columns and calculated aggregates[/green]
[dim]Columns: dept_name, avg_salary, employee_count[/dim]
[dim]Rows in result: {len(result_df)}[/dim]
        """
        console.print(Panel(result_text, border_style="green"))

        # Show intermediate result
        console.print("[dim]Result before ORDER BY:[/dim]")
        select_table = Table(show_header=True, header_style="bold green")
        select_table.add_column("Department")
        select_table.add_column("Avg Salary")
        select_table.add_column("Employee Count")

        for _, row in result_df.iterrows():
            select_table.add_row(
                row['dept_name'],
                f"${row['avg_salary']:,.0f}",
                str(row['employee_count'])
            )

        console.print(select_table)

        return result_df

    def step_7_order_by(self, current_data):
        """Step 7: ORDER BY execution"""

        console.print(
            "\n[bold cyan]Step 7: ORDER BY avg_salary DESC[/bold cyan]")
        console.print("[yellow]→ Sorts the final result set[/yellow]")

        time.sleep(1)

        # Sort the data
        sorted_data = current_data.sort_values('avg_salary', ascending=False)

        result_text = """
[green]✓ Sorted results by avg_salary in descending order[/green]
[dim]This is the final step - query execution complete![/dim]
        """
        console.print(Panel(result_text, border_style="green"))

        return sorted_data

    def show_final_result(self, final_data):
        """Display the final query result"""

        console.print("\n[bold green]🎉 Final Query Result[/bold green]\n")

        final_table = Table(
            show_header=True, header_style="bold green", title="Query Result")
        final_table.add_column("Department", style="cyan")
        final_table.add_column(
            "Average Salary", style="yellow", justify="right")
        final_table.add_column(
            "Employee Count", style="magenta", justify="center")

        for _, row in final_data.iterrows():
            final_table.add_row(
                row['dept_name'],
                f"${row['avg_salary']:,.0f}",
                str(row['employee_count'])
            )

        console.print(final_table)


def demonstrate_execution_order():
    """Main function to demonstrate SQL execution order step by step"""

    demo = SQLExecutionDemo()

    # Introduction
    intro_text = """
[bold blue]🔍 SQL Execution Order Demonstration[/bold blue]

Watch how a SQL query is executed step-by-step by the database engine!

[yellow]We'll trace through this query:[/yellow]
[dim]The engine processes clauses in a different order than how we write them.[/dim]
    """

    console.print(Panel(intro_text, border_style="blue"))

    # Show sample data
    demo.show_sample_data()
    console.input("\n[dim]Press Enter to see the query...[/dim]")

    # Show the query
    demo.show_query()
    console.input(
        "\n[dim]Press Enter to start execution demonstration...[/dim]")

    console.print("\n" + "="*70)
    console.print("[bold yellow]🚀 Starting Query Execution...[/bold yellow]")
    console.print("="*70)

    # Execute step by step
    try:
        # Step 1: FROM
        current_data = demo.step_1_from()
        console.input("\n[dim]Press Enter for next step...[/dim]")

        # Step 2: JOIN
        current_data = demo.step_2_join(current_data)
        console.input("\n[dim]Press Enter for next step...[/dim]")

        # Step 3: WHERE
        current_data = demo.step_3_where(current_data)
        console.input("\n[dim]Press Enter for next step...[/dim]")

        # Step 4: GROUP BY
        grouped_data = demo.step_4_group_by(current_data)
        console.input("\n[dim]Press Enter for next step...[/dim]")

        # Step 5: HAVING
        filtered_groups = demo.step_5_having(grouped_data)
        console.input("\n[dim]Press Enter for next step...[/dim]")

        # Step 6: SELECT
        selected_data = demo.step_6_select(filtered_groups)
        console.input("\n[dim]Press Enter for final step...[/dim]")

        # Step 7: ORDER BY
        final_data = demo.step_7_order_by(selected_data)

        # Show final result
        console.print("\n" + "="*70)
        demo.show_final_result(final_data)
        console.print("="*70)

        # Summary
        summary_text = """
[bold green]✅ Execution Complete![/bold green]

[yellow]Execution Order Summary:[/yellow]
1. FROM → Located employees table
2. JOIN → Combined with departments table  
3. WHERE → Filtered employees with salary > 50,000
4. GROUP BY → Grouped by department
5. HAVING → Kept groups with more than 1 employee
6. SELECT → Calculated averages and counts
7. ORDER BY → Sorted by average salary (descending)

[cyan]This order ensures optimal performance and correct results![/cyan]
        """

        console.print(
            Panel(summary_text, title="Demonstration Complete", border_style="green"))

    except KeyboardInterrupt:
        console.print(
            "\n[yellow]Demonstration interrupted. Thanks for learning![/yellow]")


if __name__ == "__main__":
    demonstrate_execution_order()
