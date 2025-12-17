from datetime import datetime

class Project:
    def __init__(self, name, description, start_date, end_date):
        self.id = None  # Будет установлено базой данных
        self.name = name
        self.description = description
        self.start_date = start_date
        self.end_date = end_date
        self.status = 'active'

    def update_status(self, new_status):
        self.status = new_status

    def get_progress(self):
        # TODO: Реализовать расчет прогресса на основе задач проекта
        return 0  # Заглушка

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'status': self.status
        }