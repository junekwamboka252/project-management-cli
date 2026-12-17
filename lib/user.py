
from lib.person import Person


class User(Person):
    id_counter = 1

    def __init__(self, name, email):
        super().__init__(name, email)

        self.user_id = User.id_counter
        User.id_counter += 1

        self.projects = []

    def add_project(self, project):
        self.projects.append(project)

    @classmethod
    def create_from_data(cls, users_data):
        users = []

        for data in users_data:
            try:
                user_id = data["id"]
                name = data["name"]
                email = data["email"]

                if not isinstance(user_id, int) or user_id <= 0:
                    continue

                if not isinstance(name, str) or not isinstance(email, str):
                    continue

                user = cls(name, email)
                user.user_id = user_id
                users.append(user)

            except (KeyError, TypeError, ValueError, AttributeError):
                continue

        return users

    def __str__(self):
        return f"User {self.user_id}: {self.name} ({self.email})"
