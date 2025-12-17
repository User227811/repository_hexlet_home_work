import pytest
from unittest.mock import Mock
from controllers.task_controller import TaskController
from controllers.project_controller import ProjectController
from controllers.user_controller import UserController

# Пример теста для TaskController
def test_add_task():
    mock_db_manager = Mock()
    task_controller = TaskController(mock_db_manager)
    task_controller.add_task("Test", "Desc", 1, "2023-12-31", 1, 1)
    mock_db_manager.add_task.assert_called_once()  # Проверяем, что метод add_task был вызван

def test_add_project():
    mock_db_manager = Mock()
    project_controller = ProjectController(mock_db_manager)
    project_controller.add_project("Test", "Desc", "2023-01-01", "2023-01-15")
    mock_db_manager.add_project.assert_called_once()

def test_add_user():
    mock_db_manager = Mock()
    user_controller = UserController(mock_db_manager)
    user_controller.add_user("testuser", "test@example.com", "developer")
    mock_db_manager.add_user.assert_called_once()