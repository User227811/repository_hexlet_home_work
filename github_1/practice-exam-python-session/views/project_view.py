import tkinter as tk
from tkinter import ttk, messagebox

class ProjectView(ttk.Frame):
    def __init__(self, parent, project_controller):
        super().__init__(parent)
        self.project_controller = project_controller
        self.pack(expand=True, fill="both")

        # TODO: Добавить элементы управления для проектов (форма, таблица, прогресс)
        label = tk.Label(self, text="Project Management")
        label.pack(pady=10)