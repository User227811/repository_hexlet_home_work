import pytest
import datetime
from database.database_manager import DatabaseManager
from models.task import Task
from models.project import Project
from models.user import User

@pytest.fixture
def db_manager():
    db_manager = DatabaseManager(db_name=':memory:')  # Используем in-memory базу данных для тестов
    db_manager.create_task_table()
    db_manager.create_project_table()
    db_manager.create_user_table()
    return db_manager

def test_add_and_get_task(db_manager):
    task = Task("Test Task", "Description", 1, datetime.datetime.now(), 1, 1)
    task_id = db_manager.add_task(task)
    retrieved_task = db_manager.get_task_by_id(task_id)
    assert retrieved_task.title == "Test Task"

def test_add_and_get_project(db_manager):
    start_date = datetime.datetime(2023, 1, 1)
    end_date = datetime.datetime(2023, 1, 15)
    project = Project("Test Project", "Description", start_date, end_date)
    project_id = db_manager.add_project(project)
    retrieved_project = db_manager.get_project_by_id(project_id)
    assert retrieved_project.name == "Test Project"

def test_add_and_get_user(db_manager):
    user = User("testuser", "test@example.com", "developer")
    user_id = db_manager.add_user(user)
    retrieved_user = db_manager.get_user_by_id(user_id)
    assert retrieved_user.username == "testuser"