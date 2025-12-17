import sqlite3
from models.task import Task
from models.project import Project
from models.user import User
from datetime import datetime

class DatabaseManager:
    def __init__(self, db_name='tasks.db'):
        self.db_name = db_name
        self.conn = None

    def connect(self):
        self.conn = sqlite3.connect(self.db_name)
        return self.conn.cursor()

    def close(self):
        if self.conn:
            self.conn.close()

    def create_task_table(self):
        cursor = self.connect()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                priority INTEGER,
                status TEXT,
                due_date TEXT,
                project_id INTEGER,
                assignee_id INTEGER
            )
        """)
        self.conn.commit()
        self.close()

    def add_task(self, task):

        cursor = self.connect()
        cursor.execute("""
            INSERT INTO tasks (title, description, priority, status, due_date, project_id, assignee_id)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (task.title, task.description, task.priority, task.status,
              task.due_date.isoformat() if task.due_date else None, task.project_id, task.assignee_id))

        task.id = cursor.lastrowid # Получаем ID добавленной записи
        self.conn.commit()
        self.close()
        return task.id


    def get_task_by_id(self, task_id):
        cursor = self.connect()
        cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
        row = cursor.fetchone()
        self.close()

        if row:
            return Task(row[1], row[2], row[3], datetime.datetime.fromisoformat(row[5]) if row[5] else None, row[6], row[7])
        else:
            return None

    def get_all_tasks(self):
        cursor = self.connect()
        cursor.execute("SELECT * FROM tasks")
        rows = cursor.fetchall()
        self.close()
        tasks = []
        for row in rows:
             task = Task(row[1], row[2], row[3], datetime.datetime.fromisoformat(row[5]) if row[5] else None, row[6], row[7])
             task.id = row[0]
             tasks.append(task)
        return tasks


    def update_task(self, task_id, **kwargs):
        cursor = self.connect()
        set_values = ', '.join([f"{key} = ?" for key in kwargs])
        cursor.execute(f"UPDATE tasks SET {set_values} WHERE id = ?", (*kwargs.values(), task_id))
        self.conn.commit()
        self.close()

    def delete_task(self, task_id):
        cursor = self.connect()
        cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        self.conn.commit()
        self.close()

    def search_tasks(self, query):
        cursor = self.connect()
        cursor.execute("SELECT * FROM tasks WHERE title LIKE ? OR description LIKE ?", ('%' + query + '%', '%' + query + '%',))
        rows = cursor.fetchall()
        self.close()
        tasks = []
        for row in rows:
             task = Task(row[1], row[2], row[3], datetime.datetime.fromisoformat(row[5]) if row[5] else None, row[6], row[7])
             task.id = row[0]
             tasks.append(task)
        return tasks


    def get_tasks_by_project(self, project_id):
        cursor = self.connect()
        cursor.execute("SELECT * FROM tasks WHERE project_id = ?", (project_id,))
        rows = cursor.fetchall()
        self.close()
        tasks = []
        for row in rows:
             task = Task(row[1], row[2], row[3], datetime.datetime.fromisoformat(row[5]) if row[5] else None, row[6], row[7])
             task.id = row[0]
             tasks.append(task)
        return tasks

    def get_tasks_by_user(self, user_id):
        cursor = self.connect()
        cursor.execute("SELECT * FROM tasks WHERE assignee_id = ?", (user_id,))
        rows = cursor.fetchall()
        self.close()
        tasks = []
        for row in rows:
             task = Task(row[1], row[2], row[3], datetime.datetime.fromisoformat(row[5]) if row[5] else None, row[6], row[7])
             task.id = row[0]
             tasks.append(task)
        return tasks

    def create_project_table(self):
        cursor = self.connect()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT,
                start_date TEXT,
                end_date TEXT,
                status TEXT
            )
        """)
        self.conn.commit()
        self.close()

    def add_project(self, project):
        cursor = self.connect()
        cursor.execute("""
            INSERT INTO projects (name, description, start_date, end_date, status)
            VALUES (?, ?, ?, ?, ?)
        """, (project.name, project.description, project.start_date.isoformat() if project.start_date else None,
              project.end_date.isoformat() if project.end_date else None, project.status))
        project.id = cursor.lastrowid
        self.conn.commit()
        self.close()
        return project.id

    def get_project_by_id(self, project_id):
        cursor = self.connect()
        cursor.execute("SELECT * FROM projects WHERE id = ?", (project_id,))
        row = cursor.fetchone()
        self.close()
        if row:
            return Project(row[1], row[2], datetime.datetime.fromisoformat(row[3]) if row[3] else None, datetime.datetime.fromisoformat(row[4]) if row[4] else None)
        else:
            return None

    def get_all_projects(self):
        cursor = self.connect()
        cursor.execute("SELECT * FROM projects")
        rows = cursor.fetchall()
        self.close()
        projects = []
        for row in rows:
            project = Project(row[1], row[2], datetime.datetime.fromisoformat(row[3]) if row[3] else None, datetime.datetime.fromisoformat(row[4]) if row[4] else None)
            project.id = row[0]
            projects.append(project)
        return projects

    def update_project(self, project_id, **kwargs):
        cursor = self.connect()
        set_values = ', '.join([f"{key} = ?" for key in kwargs])
        cursor.execute(f"UPDATE projects SET {set_values} WHERE id = ?", (*kwargs.values(), project_id))
        self.conn.commit()
        self.close()

    def delete_project(self, project_id):
        cursor = self.connect()
        cursor.execute("DELETE FROM projects WHERE id = ?", (project_id,))
        self.conn.commit()
        self.close()

    def create_user_table(self):
        cursor = self.connect()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                email TEXT,
                role TEXT,
                registration_date TEXT
            )
        """)
        self.conn.commit()
        self.close()

    def add_user(self, user):
        cursor = self.connect()
        cursor.execute("""
            INSERT INTO users (username, email, role, registration_date)
            VALUES (?, ?, ?, ?)
        """, (user.username, user.email, user.role, user.registration_date.isoformat() if user.registration_date else None))
        user.id = cursor.lastrowid
        self.conn.commit()
        self.close()
        return user.id

    def get_user_by_id(self, user_id):
        cursor = self.connect()
        cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
        row = cursor.fetchone()
        self.close()

        if row:
            return User(row[1], row[2], row[3])
        else:
            return None

    def get_all_users(self):
        cursor = self.connect()
        cursor.execute("SELECT * FROM users")
        rows = cursor.fetchall()
        self.close()
        users = []
        for row in rows:
            user = User(row[1], row[2], row[3])
            user.id = row[0]
            users.append(user)
        return users

    def update_user(self, user_id, **kwargs):
        cursor = self.connect()
        set_values = ', '.join([f"{key} = ?" for key in kwargs])
        cursor.execute(f"UPDATE users SET {set_values} WHERE id = ?", (*kwargs.values(), user_id))
        self.conn.commit()
        self.close()

    def delete_user(self, user_id):
        cursor = self.connect()
        cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
        self.conn.commit()
        self.close()