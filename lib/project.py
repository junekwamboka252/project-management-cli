
class Project:
    id_counter = 1

    def __init__(self, title, description, owner):
        self.project_id = Project.id_counter
        Project.id_counter += 1

        self.title = title
        self.description = description
        self.owner = owner
        self.tasks = []

        owner.add_project(self)

    def add_task(self, task):
        self.tasks.append(task)

    def update_details(self, title=None, description=None):
        if title is not None:
            if not title.strip():
                raise ValueError("Project title cannot be empty.")
            self.title = title

        if description is not None:
            if not description.strip():
                raise ValueError("Project description cannot be empty.")
            self.description = description

    @classmethod
    def create_from_data(cls, projects_data, user_lookup):
        projects = []

        for data in projects_data:
            try:
                project_id = data["id"]
                title = data["title"]
                description = data["description"]
                owner_id = data["owner_id"]

                if not isinstance(project_id, int) or project_id <= 0:
                    continue

                if not isinstance(title, str):
                    continue

                if not isinstance(description, str):
                    continue

                owner = user_lookup.get(owner_id)

                if owner is None:
                    continue

                project = cls(title, description, owner)
                project.project_id = project_id
                projects.append(project)

            except (KeyError, TypeError, ValueError, AttributeError):
                continue

        return projects

    def __str__(self):
        return f"Project {self.project_id}: {self.title} - Owner: {self.owner.name}"
