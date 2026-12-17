
class Task:
    id_counter = 1

    def __init__(self, title, description, project):
        self.task_id = Task.id_counter
        Task.id_counter += 1

        self.title = title
        self.description = description
        self.project = project
        self.is_complete = False
        self.contributors = []

        project.add_task(self)

    def add_contributor(self, user):
        if user not in self.contributors:
            self.contributors.append(user)

    def mark_complete(self):
        self.is_complete = True

    def update_details(self, title=None, description=None):
        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty.")
            self.title = title

        if description is not None:
            if not description.strip():
                raise ValueError("Task description cannot be empty.")
            self.description = description

    @classmethod
    def create_from_data(cls, tasks_data, project_lookup, user_lookup):
        tasks = []

        for data in tasks_data:
            try:
                task_id = data["id"]
                title = data["title"]
                description = data["description"]
                project_id = data["project_id"]
                is_complete = data["is_complete"]
                contributor_ids = data["contributors"]

                if not isinstance(task_id, int) or task_id <= 0:
                    continue

                if not isinstance(title, str):
                    continue

                if not isinstance(description, str):
                    continue

                if not isinstance(is_complete, bool):
                    continue

                if not isinstance(contributor_ids, list):
                    continue

                project = project_lookup.get(project_id)

                if project is None:
                    continue

                task = cls(title, description, project)
                task.task_id = task_id
                task.is_complete = is_complete

                for user_id in contributor_ids:
                    user = user_lookup.get(user_id)

                    if user is not None:
                        task.add_contributor(user)

                tasks.append(task)

            except (KeyError, TypeError, ValueError, AttributeError):
                continue

        return tasks

    def __str__(self):
        status = "Complete" if self.is_complete else "Pending"
        return f"Task {self.task_id}: {self.title} - {status}"
