from models.task import Task
from database.database_manager import DatabaseManager

class TaskController:
    def __init__(self, db_manager):
        self.db_manager = db_manager

    def add_task(self, title, description, priority, due_date, project_id, assignee_id):
        task = Task(title, description, priority, due_date, project_id, assignee_id)
        return self.db_manager.add_task(task)

    def get_task(self, task_id):
        return self.db_manager.get_task_by_id(task_id)

    def get_all_tasks(self):
        return self.db_manager.get_all_tasks()

    def update_task(self, task_id, **kwargs):
        self.db_manager.update_task(task_id, **kwargs)

    def delete_task(self, task_id):
        self.db_manager.delete_task(task_id)

    def search_tasks(self, query):
        return self.db_manager.search_tasks(query)

    def update_task_status(self, task_id, new_status):
        self.db_manager.update_task(task_id, status=new_status)

    def get_overdue_tasks(self):
        all_tasks = self.db_manager.get_all_tasks()
        overdue_tasks = [task for task in all_tasks if task.is_overdue()]
        return overdue_tasks

    def get_tasks_by_project(self, project_id):
        return self.db_manager.get_tasks_by_project(project_id)

    def get_tasks_by_user(self, user_id):
        return self.db_manager.get_tasks_by_user(user_id)