"""
Sample data generator for SQL execution order examples
"""

import csv
import os


def create_sample_csv_files():
    """Create CSV files with sample data for the examples"""

    # Create data directory if it doesn't exist
    os.makedirs('data', exist_ok=True)

    # Employees data
    employees_data = [
        ['employee_id', 'name', 'department', 'salary', 'hire_date'],
        [1, 'Alice Johnson', 'Sales', 55000, '2020-01-15'],
        [2, 'Bob Smith', 'Engineering', 75000, '2019-03-22'],
        [3, 'Carol Davis', 'Sales', 48000, '2021-07-10'],
        [4, 'David Wilson', 'Engineering', 82000, '2018-11-05'],
        [5, 'Eve Brown', 'Marketing', 52000, '2020-09-18'],
        [6, 'Frank Miller', 'Engineering', 78000, '2019-08-14'],
        [7, 'Grace Lee', 'Marketing', 60000, '2021-02-28'],
        [8, 'Henry Taylor', 'Sales', 45000, '2022-01-12']
    ]

    # Departments data
    departments_data = [
        ['dept_name', 'manager', 'budget'],
        ['Sales', 'Alice Johnson', 150000],
        ['Engineering', 'David Wilson', 300000],
        ['Marketing', 'Grace Lee', 120000],
        ['HR', 'Sarah Connor', 80000]
    ]

    # Sales data
    sales_data = [
        ['order_id', 'customer_id', 'product', 'amount', 'order_date', 'region'],
        [1, 101, 'Laptop', 1200, '2023-01-15', 'North'],
        [2, 102, 'Mouse', 25, '2023-01-16', 'South'],
        [3, 101, 'Keyboard', 75, '2023-01-17', 'North'],
        [4, 103, 'Monitor', 300, '2023-01-18', 'East'],
        [5, 104, 'Laptop', 1200, '2023-01-19', 'West'],
        [6, 102, 'Headphones', 150, '2023-01-20', 'South'],
        [7, 105, 'Tablet', 500, '2023-01-21', 'East'],
        [8, 103, 'Mouse', 25, '2023-01-22', 'East'],
        [9, 104, 'Monitor', 300, '2023-01-23', 'West'],
        [10, 101, 'Keyboard', 75, '2023-01-24', 'North']
    ]

    # Customers data
    customers_data = [
        ['customer_id', 'name', 'tier', 'signup_date'],
        [101, 'Alice Corp', 'Premium', '2022-06-15'],
        [102, 'Bob Industries', 'Standard', '2022-08-20'],
        [103, 'Carol LLC', 'Premium', '2022-03-10'],
        [104, 'David Ltd', 'Standard', '2022-11-05'],
        [105, 'Eve Enterprises', 'Premium', '2022-09-12']
    ]

    # Write CSV files
    datasets = [
        ('employees.csv', employees_data),
        ('departments.csv', departments_data),
        ('sales.csv', sales_data),
        ('customers.csv', customers_data)
    ]

    for filename, data in datasets:
        filepath = os.path.join('data', filename)
        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerows(data)
        print(f"Created {filepath}")


if __name__ == "__main__":
    create_sample_csv_files()
    print("Sample CSV files created successfully!")
