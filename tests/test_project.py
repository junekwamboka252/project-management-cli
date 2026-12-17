import pytest
from lib.user import User
from lib.project import Project


def test_project_creation():
    user = User("June", "june@gmail.com")
    project = Project("Campus Connect", "University platform", user)

    assert project.title == "Campus Connect"
    assert project.description == "University platform"
    assert project.owner == user
    assert project.tasks == []
    assert project in user.projects


def test_project_update():
    user = User("June", "june@gmail.com")
    project = Project("Old Title", "Old Description", user)

    project.update_details("New Title", "New Description")

    assert project.title == "New Title"
    assert project.description == "New Description"


def test_project_invalid_title():
    user = User("June", "june@gmail.com")
    project = Project("Campus Connect", "University platform", user)

    with pytest.raises(ValueError):
        project.update_details(title="")


def test_project_invalid_description():
    user = User("June", "june@gmail.com")
    project = Project("Campus Connect", "University platform", user)

    with pytest.raises(ValueError):
        project.update_details(description="")