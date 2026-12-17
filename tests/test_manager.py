
from lib.manager import Manager


def test_add_user():
    manager = Manager()

    user = manager.add_user("June", "june@gmail.com")

    assert user.name == "June"
    assert user.email == "june@gmail.com"
    assert user in manager.users


def test_add_project():
    manager = Manager()
    user = manager.add_user("June", "june@gmail.com")

    project = manager.add_project(
        "Campus Connect",
        "University platform",
        user.user_id
    )

    assert project.title == "Campus Connect"
    assert project.owner == user
    assert project in manager.projects


def test_add_task():
    manager = Manager()
    user = manager.add_user("June", "june@gmail.com")
    project = manager.add_project(
        "Campus Connect",
        "University platform",
        user.user_id
    )

    task = manager.add_task(
        "Build Login Page",
        "Create login interface",
        project.project_id
    )

    assert task.title == "Build Login Page"
    assert task.project == project
    assert task in manager.tasks


def test_invalid_user():
    manager = Manager()

    try:
        manager.add_project("Test", "Description", 999)
        assert False
    except ValueError as error:
        assert str(error) == "User not found."


def test_invalid_project():
    manager = Manager()

    try:
        manager.add_task("Test", "Description", 999)
        assert False
    except ValueError as error:
        assert str(error) == "Project not found."


def test_complete_task():
    manager = Manager()
    user = manager.add_user("June", "june@gmail.com")
    project = manager.add_project(
        "Campus Connect",
        "University platform",
        user.user_id
    )
    task = manager.add_task(
        "Build Login Page",
        "Create login interface",
        project.project_id
    )

    manager.complete_task(task.task_id)

    assert task.is_complete is True


def test_update_task():
    manager = Manager()
    user = manager.add_user("June", "june@gmail.com")
    project = manager.add_project(
        "Campus Connect",
        "University platform",
        user.user_id
    )
    task = manager.add_task(
        "Old Title",
        "Old Description",
        project.project_id
    )

    manager.update_task(
        task.task_id,
        "New Title",
        "New Description"
    )

    assert task.title == "New Title"
    assert task.description == "New Description"


from utils.file_handler import FileHandler


def test_save_and_load_data(tmp_path):
    manager = Manager()

    manager.user_handler = FileHandler(tmp_path / "users.json")
    manager.project_handler = FileHandler(tmp_path / "projects.json")
    manager.task_handler = FileHandler(tmp_path / "tasks.json")

    user = manager.add_user("June", "june@gmail.com")
    project = manager.add_project(
        "Campus Connect",
        "University platform",
        user.user_id
    )
    task = manager.add_task(
        "Build Login Page",
        "Create login interface",
        project.project_id
    )

    task.add_contributor(user)
    task.mark_complete()

    manager.save_data()

    new_manager = Manager()

    new_manager.user_handler = FileHandler(tmp_path / "users.json")
    new_manager.project_handler = FileHandler(tmp_path / "projects.json")
    new_manager.task_handler = FileHandler(tmp_path / "tasks.json")

    new_manager.load_data()

    assert len(new_manager.users) == 1
    assert len(new_manager.projects) == 1
    assert len(new_manager.tasks) == 1

    loaded_task = new_manager.tasks[0]

    assert loaded_task.title == "Build Login Page"
    assert loaded_task.is_complete is True
    assert loaded_task.contributors[0].name == "June"
    assert loaded_task.project.title == "Campus Connect"

