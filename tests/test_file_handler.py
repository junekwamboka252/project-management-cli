
import json
from utils.file_handler import FileHandler


def test_save_data(tmp_path):
    file_path = tmp_path / "test.json"
    handler = FileHandler(file_path)

    data = [{"name": "June", "email": "june@gmail.com"}]

    handler.save(data)

    with open(file_path, "r") as file:
        saved_data = json.load(file)

    assert saved_data == data


def test_load_data(tmp_path):
    file_path = tmp_path / "test.json"

    data = [{"name": "June", "email": "june@gmail.com"}]

    with open(file_path, "w") as file:
        json.dump(data, file)

    handler = FileHandler(file_path)

    assert handler.load() == data


def test_load_missing_file(tmp_path):
    file_path = tmp_path / "missing.json"
    handler = FileHandler(file_path)

    assert handler.load() == []


def test_load_invalid_json(tmp_path):
    file_path = tmp_path / "invalid.json"

    with open(file_path, "w") as file:
        file.write("invalid json content")

    handler = FileHandler(file_path)

    assert handler.load() == []


def test_load_json_with_wrong_structure(tmp_path):
    file_path = tmp_path / "wrong.json"

    with open(file_path, "w") as file:
        json.dump({"name": "June"}, file)

    handler = FileHandler(file_path)

    assert handler.load() == []


def test_load_json_with_invalid_records(tmp_path):
    file_path = tmp_path / "invalid_records.json"

    with open(file_path, "w") as file:
        json.dump(["June", 123], file)

    handler = FileHandler(file_path)

    assert handler.load() == []
