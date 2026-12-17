
import pytest
from lib.user import User
from lib.person import Person


def test_user_creation():
    user = User("June", "june@gmail.com")

    assert user.name == "June"
    assert user.email == "june@gmail.com"
    assert user.user_id is not None
    assert user.projects == []


def test_user_inherits_from_person():
    user = User("June", "june@gmail.com")

    assert isinstance(user, Person)


def test_user_invalid_name():
    with pytest.raises(ValueError):
        User("", "june@gmail.com")


def test_user_invalid_email():
    with pytest.raises(ValueError):
        User("June", "invalid-email")
