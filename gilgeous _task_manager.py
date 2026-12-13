"""
Author: Lesa Gilgeous
Date: 2026-12-12
Description: A personal task manager using a SQLite database.
Tier attempted: Base
"""

import sqlite3


def create_connection(db_file):
    """Connect to the SQLite database and return the connection."""
    try:
        return sqlite3.connect(db_file)
    except sqlite3.Error as error:
        print(f"Database connection error: {error}")
        return None


def create_table(conn):
    """Create the tasks table if it does not already exist."""
    try:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                priority TEXT,
                due_date TEXT,
                status TEXT NOT NULL,
                project_id INTEGER
            )
        """)
        conn.commit()
    except sqlite3.Error as error:
        print(f"Error creating table: {error}")


def add_task(conn, title, description, priority, due_date):
    """Add a task to the database and return its ID."""
    try:
        cursor = conn.cursor()
        cursor.execute(
            """INSERT INTO tasks
               (title, description, priority, due_date, status, project_id)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (title, description, priority, due_date, "Pending", None)
        )
        conn.commit()
        return cursor.lastrowid
    except sqlite3.Error as error:
        print(f"Error adding task: {error}")
        return None


def get_all_tasks(conn):
    """Retrieve and return all tasks from the database."""
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM tasks")
        return cursor.fetchall()
    except sqlite3.Error as error:
        print(f"Error retrieving tasks: {error}")
        return []


if __name__ == "__main__":
    conn = create_connection("tasks.db")

    if conn is None:
        print("Could not connect to the database.")
        raise SystemExit

    create_table(conn)

    # Uncomment this block when you want to add a test task.
    # Running it repeatedly will add duplicate tasks.
    
    # task_id = add_task(
    #     conn,
    #     title="Buy groceries",
    #     description="Get milk and bread",
    #     priority="Medium",
    #     due_date="2026-12-20"
    # )
    #
    # if task_id is not None:
    #     print(f"Task added with ID: {task_id}")

    for task in get_all_tasks(conn):
        print(task)

    conn.close()