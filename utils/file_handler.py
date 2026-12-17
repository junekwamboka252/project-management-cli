
import json
import os


class FileHandler:
    def __init__(self, filename):
        self.filename = filename

    def save(self, data):
        try:
            with open(self.filename, "w") as file:
                json.dump(data, file, indent=4)
        except OSError as error:
            print(f"Error saving data: {error}")

    def load(self):
        if not os.path.exists(self.filename):
            return []

        try:
            with open(self.filename, "r") as file:
                data = json.load(file)

                if not isinstance(data, list):
                    raise ValueError("JSON data must be a list.")

                if not all(isinstance(item, dict) for item in data):
                    raise ValueError("Each JSON record must be an object.")

                return data

        except (json.JSONDecodeError, OSError, ValueError) as error:
            print(f"Error loading data: {error}")
            return []
