# Главное окно приложения согласно README.md

import tkinter as tk
from tkinter import ttk
from views.book_view import BookView
from views.reader_view import ReaderView
from views.loan_view import LoanView

class MainWindow:
    def __init__(self, master, task_controller, project_controller, user_controller):
        self.master = master
        master.title("Task Management System")

        self.notebook = ttk.Notebook(master)
        self.notebook.pack(expand=True, fill="both")

        # Создание вкладок
        self.task_tab = task_view.TaskView(self.notebook, task_controller)
        self.project_tab = project_view.ProjectView(self.notebook, project_controller)
        self.user_tab = user_view.UserView(self.notebook, user_controller)

        self.notebook.add(self.task_tab, text="Tasks")
        self.notebook.add(self.project_tab, text="Projects")
        self.notebook.add(self.user_tab, text="Users")

# Пример использования (в main.py):
# root = tk.Tk()
# main_window = MainWindow(root, task_controller, project_controller, user_controller)
# root.mainloop()