import datetime

class Task:
    def __init__(self, title, description, priority, due_date, project_id, assignee_id):
        self.id = None  # Будет установлено базой данных
        self.title = title
        self.description = description
        self.priority = priority
        self.status = 'pending'
        self.due_date = due_date
        self.project_id = project_id
        self.assignee_id = assignee_id

    def update_status(self, new_status):
        self.status = new_status

    def is_overdue(self):
        return datetime.datetime.now() > self.due_date

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'priority': self.priority,
            'status': self.status,
            'due_date': self.due_date.isoformat() if self.due_date else None,
            'project_id': self.project_id,
            'assignee_id': self.assignee_id
        }