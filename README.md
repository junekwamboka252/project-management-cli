
# Python Project Management CLI Tool

## Description

The Python Project Management CLI Tool is a command-line application designed to help development teams manage users, projects, and tasks.

It allows users to create and manage projects, assign tasks, track task completion, and assign contributors. The application uses object-oriented programming and JSON file storage to maintain data between sessions.

## Features

- Create and list users.
- Create projects and assign them to users.
- View all projects or filter projects by user.
- Edit project details.
- Create and list tasks.
- Edit task details.
- Mark tasks as complete.
- Assign contributors to tasks.
- Save and load data using JSON files.
- Display information using Rich tables.
- Handle invalid input and missing records.

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- Argparse
- JSON
- Rich
- Pytest

## Project Structure

```text
project-management-cli/
├── data/
│   ├── users.json
│   ├── projects.json
│   └── tasks.json
├── lib/
│   ├── person.py
│   ├── user.py
│   ├── project.py
│   ├── task.py
│   └── manager.py
├── tests/
│   ├── test_manager.py
│   ├── test_project.py
│   ├── test_task.py
│   ├── test_user.py
│   └── test_file_handler.py
├── utils/
│   └── file_handler.py
├── main.py
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/junekwamboka252/project-management-cli.git
```

### 2. Navigate into the project directory

```bash
cd project-management-cli
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

On Linux or macOS:

```bash
source venv/bin/activate
```

On Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Usage

Run commands from the project directory using:

```bash
python main.py
```

### Available Commands

**1. Add a user**

```bash
python main.py add-user "June" "june@gmail.com"
```

**2. List users**

```bash
python main.py list-users
```

**3. Add a project**

```bash
python main.py add-project 1 "Campus Connect" "University platform"
```

**4. List projects**

```bash
python main.py list-projects
```

**5. Filter projects by user**

```bash
python main.py list-projects --user-id 1
```

**6. Edit a project**

```bash
python main.py edit-project 1 --title "Updated Project"
```

**7. Add a task**

```bash
python main.py add-task 1 "Build Login Page" "Create a responsive login page"
```

**8. List tasks**

```bash
python main.py list-tasks
```

**9. Edit a task**

```bash
python main.py edit-task 1 --title "Updated Login Page"
```

**10. Complete a task**

```bash
python main.py complete-task 1
```

**11. Add a contributor to a task**

```bash
python main.py add-contributor 1 2
```

For a complete list of commands and options, run:

```bash
python main.py --help
```

## Data Persistence

The application uses JSON files to store information:

- `users.json` stores user records.
- `projects.json` stores project records and their owners.
- `tasks.json` stores task records, project relationships, completion status, and contributors.

Data is loaded when the application starts and saved when records are created or updated.

## Running Tests

Run the automated test suite using:

```bash
python -m pytest -v
```

## Object-Oriented Programming Concepts

The project demonstrates:

- Classes and objects.
- Inheritance through the Person and User classes.
- Encapsulation using properties and setters.
- Class attributes for generating unique IDs.
- Class methods for reconstructing objects from stored data.
- One-to-many relationships between users and projects, and projects and tasks.
- Contributor relationships between tasks and users.

## Author

June Kwamboka Aming'a

GitHub: https://github.com/junekwamboka252
