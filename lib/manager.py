
from lib.user import User
from lib.project import Project
from lib.task import Task
from utils.file_handler import FileHandler


class Manager:
    def __init__(self):
        self.users = []
        self.projects = []
        self.tasks = []

        self.user_handler = FileHandler("data/users.json")
        self.project_handler = FileHandler("data/projects.json")
        self.task_handler = FileHandler("data/tasks.json")

    def add_user(self, name, email):
        user = User(name, email)
        self.users.append(user)
        return user

    def add_project(self, title, description, user_id):
        user = self.find_user(user_id)

        if user is None:
            raise ValueError("User not found.")

        project = Project(title, description, user)
        self.projects.append(project)
        return project

    def add_task(self, title, description, project_id):
        project = self.find_project(project_id)

        if project is None:
            raise ValueError("Project not found.")

        task = Task(title, description, project)
        self.tasks.append(task)
        return task

    def find_user(self, user_id):
        for user in self.users:
            if user.user_id == user_id:
                return user
        return None

    def find_project(self, project_id):
        for project in self.projects:
            if project.project_id == project_id:
                return project
        return None

    def update_project(self, project_id, title=None, description=None):
        project = self.find_project(project_id)

        if project is None:
            raise ValueError("Project not found.")

        project.update_details(title, description)
        return project

    def find_task(self, task_id):
        for task in self.tasks:
            if task.task_id == task_id:
                return task
        return None

    def update_task(self, task_id, title=None, description=None):
        task = self.find_task(task_id)

        if task is None:
            raise ValueError("Task not found.")

        task.update_details(title, description)
        return task

    def complete_task(self, task_id):
        task = self.find_task(task_id)

        if task is None:
            raise ValueError("Task not found.")

        task.mark_complete()
        return task

    def add_contributor(self, task_id, user_id):
        task = self.find_task(task_id)

        if task is None:
            raise ValueError("Task not found.")

        user = self.find_user(user_id)

        if user is None:
            raise ValueError("User not found.")

        task.add_contributor(user)
        return task

    def list_users(self):
        return self.users

    def list_projects(self):
        return self.projects

    def list_tasks(self):
        return self.tasks

    def save_data(self):
        users_data = [
            {
                "id": user.user_id,
                "name": user.name,
                "email": user.email
            }
            for user in self.users
        ]

        projects_data = [
            {
                "id": project.project_id,
                "title": project.title,
                "description": project.description,
                "owner_id": project.owner.user_id
            }
            for project in self.projects
        ]

        tasks_data = [
            {
                "id": task.task_id,
                "title": task.title,
                "description": task.description,
                "project_id": task.project.project_id,
                "is_complete": task.is_complete,
                "contributors": [
                    user.user_id for user in task.contributors
                ]
            }
            for task in self.tasks
        ]

        self.user_handler.save(users_data)
        self.project_handler.save(projects_data)
        self.task_handler.save(tasks_data)

    
    def load_data(self):
        self.users = []
        self.projects = []
        self.tasks = []

        users_data = self.user_handler.load()
        projects_data = self.project_handler.load()
        tasks_data = self.task_handler.load()

        # Load users
        self.users = User.create_from_data(users_data)

        user_lookup = {
            user.user_id: user for user in self.users
        }

        User.id_counter = max(
            user_lookup.keys(),
            default=0
        ) + 1

        # Load projects
        self.projects = Project.create_from_data(
            projects_data,
            user_lookup
        )

        project_lookup = {
            project.project_id: project
            for project in self.projects
        }

        Project.id_counter = max(
            project_lookup.keys(),
            default=0
        ) + 1

        # Load tasks
        self.tasks = Task.create_from_data(
            tasks_data,
            project_lookup,
            user_lookup
        )

        Task.id_counter = max(
            (task.task_id for task in self.tasks),
            default=0
        ) + 1
