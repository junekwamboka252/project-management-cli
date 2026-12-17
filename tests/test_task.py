import pytest
from lib.user import User
from lib.project import Project
from lib.task import Task


def test_task_creation():
    user = User("June", "june@gmail.com")
    project = Project("Campus Connect", "University platform", user)
    task = Task("Build Login Page", "Create login interface", project)

    assert task.title == "Build Login Page"
    assert task.description == "Create login interface"
    assert task.project == project
    assert task.is_complete is False
    assert task.contributors == []
    assert task in project.tasks


def test_add_contributor():
    user = User("June", "june@gmail.com")
    project = Project("Campus Connect", "University platform", user)
    task = Task("Build Login Page", "Create login interface", project)

    task.add_contributor(user)

    assert user in task.contributors


def test_duplicate_contributor():
    user = User("June", "june@gmail.com")
    project = Project("Campus Connect", "University platform", user)
    task = Task("Build Login Page", "Create login interface", project)

    task.add_contributor(user)
    task.add_contributor(user)

    assert len(task.contributors) == 1


def test_mark_complete():
    user = User("June", "june@gmail.com")
    project = Project("Campus Connect", "University platform", user)
    task = Task("Build Login Page", "Create login interface", project)

    task.mark_complete()

    assert task.is_complete is True


def test_update_task():
    user = User("June", "june@gmail.com")
    project = Project("Campus Connect", "University platform", user)
    task = Task("Old Title", "Old Description", project)

    task.update_details("New Title", "New Description")

    assert task.title == "New Title"
    assert task.description == "New Description"


def test_invalid_task_title():
    user = User("June", "june@gmail.com")
    project = Project("Campus Connect", "University platform", user)
    task = Task("Build Login Page", "Create login interface", project)

    with pytest.raises(ValueError):
        task.update_details(title="")


def test_invalid_task_description():
    user = User("June", "june@gmail.com")
    project = Project("Campus Connect", "University platform", user)
    task = Task("Build Login Page", "Create login interface", project)

    with pytest.raises(ValueError):
        task.update_details(description="")