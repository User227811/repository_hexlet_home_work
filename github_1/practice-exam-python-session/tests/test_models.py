import pytest
import datetime
from models.task import Task
from models.project import Project
from models.user import User

def test_task_creation():
    task = Task("Test Task", "Description", 1, datetime.datetime.now(), 1, 1)
    assert task.title == "Test Task"
    assert task.status == "pending"

def test_task_overdue():
    past_date = datetime.datetime.now() - datetime.timedelta(days=1)
    task = Task("Test Task", "Description", 1, past_date, 1, 1)
    assert task.is_overdue() == True

# Аналогичные тесты для Project и User
def test_project_creation():
    start_date = datetime.datetime(2023, 1, 1)
    end_date = datetime.datetime(2023, 1, 15)
    project = Project("Test Project", "Description", start_date, end_date)
    assert project.name == "Test Project"
    assert project.status == "active"

def test_user_creation():
    user = User("testuser", "test@example.com", "developer")
    assert user.username == "testuser"
    assert user.role == "developer"