from datetime import datetime
import re

class User:
    def __init__(self, username, email, role):
        self.id = None  # Будет установлено базой данных
        self.username = username
        self.email = email
        self.role = role
        self.registration_date = datetime.datetime.now()

    def update_info(self, username=None, email=None, role=None):
        if username:
            self.username = username
        if email:
            self.email = email
        if role:
            self.role = role

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'role': self.role,
            'registration_date': self.registration_date.isoformat() if self.registration_date else None
        }