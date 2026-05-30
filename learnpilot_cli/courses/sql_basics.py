"""
SQL Basics course for LearnPilot CLI.

Covers basic queries, filtering, and aggregation.
3 chapters with 2+ exercises each.
"""

COURSE = {
    "id": "sql-basics",
    "title": "SQL Basics",
    "description": "Learn the fundamentals of SQL queries using SQLite.",
    "language": "sql",
    "difficulty": "beginner",
    "chapters": [
        {
            "id": "sql-basic-queries",
            "title": "Basic Queries",
            "lessons": [
                {
                    "id": "sql-q1",
                    "title": "Create and Insert",
                    "description": "Create a table 'students' with columns id INTEGER PRIMARY KEY, name TEXT, age INTEGER. Insert two students and select all.",
                    "starter_code": "-- Create students table\n-- Insert two students\n-- Select all\n",
                    "tests": [
                        {"type": "output_contains", "expected": "id", "description": "Should show column headers"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "CREATE TABLE students (id INTEGER PRIMARY KEY, name TEXT, age INTEGER);",
                        "INSERT INTO students (name, age) VALUES ('Alice', 20);",
                    ],
                    "solution": "CREATE TABLE students (id INTEGER PRIMARY KEY, name TEXT, age INTEGER);\nINSERT INTO students (name, age) VALUES ('Alice', 20);\nINSERT INTO students (name, age) VALUES ('Bob', 22);\nSELECT * FROM students;",
                },
                {
                    "id": "sql-q2",
                    "title": "WHERE Clause",
                    "description": "Create a products table with name TEXT and price REAL. Insert 3 products. Select only products with price > 10.",
                    "starter_code": "-- Create products table\n-- Insert 3 products (at least one with price > 10)\n-- Select products where price > 10\n",
                    "tests": [
                        {"type": "output_contains", "expected": "price", "description": "Should show price column"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Use WHERE price > 10 to filter",
                        "CREATE TABLE products (name TEXT, price REAL);",
                    ],
                    "solution": "CREATE TABLE products (name TEXT, price REAL);\nINSERT INTO products VALUES ('Pen', 5.0);\nINSERT INTO products VALUES ('Book', 25.0);\nINSERT INTO products VALUES ('Notebook', 8.5);\nSELECT * FROM products WHERE price > 10;",
                },
                {
                    "id": "sql-q3",
                    "title": "ORDER BY and LIMIT",
                    "description": "Create a scores table (name TEXT, score INTEGER). Insert 5 records. Select top 3 scores in descending order.",
                    "starter_code": "-- Create scores table\n-- Insert 5 records\n-- Select top 3 by score DESC\n",
                    "tests": [
                        {"type": "output_contains", "expected": "score", "description": "Should show score column"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "ORDER BY score DESC sorts from highest to lowest",
                        "LIMIT 3 returns only the first 3 rows",
                    ],
                    "solution": "CREATE TABLE scores (name TEXT, score INTEGER);\nINSERT INTO scores VALUES ('Alice', 85);\nINSERT INTO scores VALUES ('Bob', 92);\nINSERT INTO scores VALUES ('Carol', 78);\nINSERT INTO scores VALUES ('Dave', 95);\nINSERT INTO scores VALUES ('Eve', 88);\nSELECT * FROM scores ORDER BY score DESC LIMIT 3;",
                },
            ],
        },
        {
            "id": "sql-aggregation",
            "title": "Aggregation Functions",
            "lessons": [
                {
                    "id": "sql-agg-1",
                    "title": "COUNT and AVG",
                    "description": "Create an orders table (product TEXT, quantity INTEGER, price REAL). Insert data. Print the total count of orders and average price.",
                    "starter_code": "-- Create orders table\n-- Insert some orders\n-- Select COUNT(*) and AVG(price)\n",
                    "tests": [
                        {"type": "output_contains", "expected": "COUNT", "description": "Should show count"},
                        {"type": "output_contains", "expected": "AVG", "description": "Should show average"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "COUNT(*) counts all rows",
                        "AVG(column) calculates the average",
                    ],
                    "solution": "CREATE TABLE orders (product TEXT, quantity INTEGER, price REAL);\nINSERT INTO orders VALUES ('Apple', 10, 3.5);\nINSERT INTO orders VALUES ('Banana', 20, 2.0);\nINSERT INTO orders VALUES ('Orange', 15, 4.0);\nSELECT COUNT(*) as total_orders, AVG(price) as avg_price FROM orders;",
                },
                {
                    "id": "sql-agg-2",
                    "title": "GROUP BY",
                    "description": "Create a sales table (category TEXT, amount REAL). Insert records for 3 categories. Group by category and show sum of amounts.",
                    "starter_code": "-- Create sales table\n-- Insert records for different categories\n-- GROUP BY category, SUM(amount)\n",
                    "tests": [
                        {"type": "output_contains", "expected": "category", "description": "Should show category column"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "GROUP BY groups rows with the same value",
                        "SUM(column) adds up all values in the group",
                    ],
                    "solution": "CREATE TABLE sales (category TEXT, amount REAL);\nINSERT INTO sales VALUES ('Food', 100.0);\nINSERT INTO sales VALUES ('Food', 50.0);\nINSERT INTO sales VALUES ('Electronics', 200.0);\nINSERT INTO sales VALUES ('Electronics', 300.0);\nINSERT INTO sales VALUES ('Clothing', 150.0);\nSELECT category, SUM(amount) as total FROM sales GROUP BY category;",
                },
            ],
        },
        {
            "id": "sql-joins",
            "title": "Joins & Subqueries",
            "lessons": [
                {
                    "id": "sql-join-1",
                    "title": "INNER JOIN",
                    "description": "Create tables: departments(id,name) and employees(id,name,dept_id,salary). Insert data. Join to show employee name with department name.",
                    "starter_code": "-- Create departments and employees tables\n-- Insert data\n-- JOIN them together\n",
                    "tests": [
                        {"type": "output_contains", "expected": "name", "description": "Should show name columns"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "INNER JOIN connects rows from both tables",
                        "ON specifies the join condition",
                    ],
                    "solution": "CREATE TABLE departments (id INTEGER PRIMARY KEY, name TEXT);\nCREATE TABLE employees (id INTEGER PRIMARY KEY, name TEXT, dept_id INTEGER, salary REAL);\nINSERT INTO departments VALUES (1, 'Engineering');\nINSERT INTO departments VALUES (2, 'Marketing');\nINSERT INTO employees VALUES (1, 'Alice', 1, 80000);\nINSERT INTO employees VALUES (2, 'Bob', 2, 60000);\nINSERT INTO employees VALUES (3, 'Carol', 1, 90000);\nSELECT e.name, d.name as department FROM employees e INNER JOIN departments d ON e.dept_id = d.id;",
                },
                {
                    "id": "sql-join-2",
                    "title": "Subquery",
                    "description": "Create a products table (name TEXT, price REAL, category TEXT). Insert data. Use a subquery to find products with price above the average price of their category.",
                    "starter_code": "-- Create products table\n-- Insert data\n-- Use subquery to find above-average priced products\n",
                    "tests": [
                        {"type": "output_contains", "expected": "name", "description": "Should show product names"},
                        {"type": "no_error"},
                    ],
                    "hints": [
                        "Subquery in WHERE: WHERE price > (SELECT AVG(price) FROM products WHERE category = p.category)",
                        "Use a table alias in the subquery",
                    ],
                    "solution": "CREATE TABLE products (name TEXT, price REAL, category TEXT);\nINSERT INTO products VALUES ('Phone', 500, 'Electronics');\nINSERT INTO products VALUES ('Laptop', 1000, 'Electronics');\nINSERT INTO products VALUES ('Shirt', 30, 'Clothing');\nINSERT INTO products VALUES ('Jacket', 100, 'Clothing');\nSELECT name, price, category FROM products p WHERE price > (SELECT AVG(price) FROM products WHERE category = p.category);",
                },
            ],
        },
    ],
}
