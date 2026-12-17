
import argparse
from rich.console import Console
from rich.table import Table
from lib.manager import Manager


console = Console()


def main():
    parser = argparse.ArgumentParser(
        description="Python Project Management CLI Tool"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Add user command
    add_user_parser = subparsers.add_parser(
        "add-user",
        help="Add a new user"
    )
    add_user_parser.add_argument("name")
    add_user_parser.add_argument("email")

    # List users command
    subparsers.add_parser(
        "list-users",
        help="Display all users"
    )

    # Add project command
    add_project_parser = subparsers.add_parser(
        "add-project",
        help="Add a project to a user"
    )
    add_project_parser.add_argument("user_id", type=int)
    add_project_parser.add_argument("title")
    add_project_parser.add_argument("description")
        # Edit task command
    edit_task_parser = subparsers.add_parser(
        "edit-task",
        help="Update task details"
    )
    edit_task_parser.add_argument("task_id", type=int)
    edit_task_parser.add_argument("--title")
    edit_task_parser.add_argument("--description")
        # Edit project command
    edit_project_parser = subparsers.add_parser(
        "edit-project",
        help="Update project details"
    )
    edit_project_parser.add_argument("project_id", type=int)
    edit_project_parser.add_argument("--title")
    edit_project_parser.add_argument("--description")

    # List projects command
    list_projects_parser = subparsers.add_parser(
        "list-projects",
        help="Display projects"
    )
    list_projects_parser.add_argument(
        "--user-id",
        type=int,
        help="Filter projects by user ID"
    )

    # Add task command
    add_task_parser = subparsers.add_parser(
        "add-task",
        help="Add a task to a project"
    )
    add_task_parser.add_argument("project_id", type=int)
    add_task_parser.add_argument("title")
    add_project_parser.add_argument("description")

    # Edit task command

     # List tasks command
    subparsers.add_parser(
        "list-tasks",
        help="Display all tasks"
    )
    complete_task_parser = subparsers.add_parser(
        "complete-task",
        help="Mark a task as complete"
    )
    complete_task_parser.add_argument("task_id", type=int)
    # Add contributor command
    contributor_parser = subparsers.add_parser(
        "add-contributor",
        help="Assign a user to a task"
    )
    contributor_parser.add_argument("task_id", type=int)
    contributor_parser.add_argument("user_id", type=int)

    args = parser.parse_args()

    manager = Manager()
    manager.load_data()

    try:
        if args.command == "add-user":
            user = manager.add_user(args.name, args.email)
            manager.save_data()
            console.print(f"[green]User created: {user}[/green]")

        elif args.command == "list-users":
            table = Table(title="Users")
            table.add_column("ID")
            table.add_column("Name")
            table.add_column("Email")

            for user in manager.list_users():
                table.add_row(
                    str(user.user_id),
                    user.name,
                    user.email
                )

            console.print(table)

        elif args.command == "add-project":
            project = manager.add_project(
                args.title,
                args.description,
                args.user_id
            )
            manager.save_data()
            console.print(f"[green]Project created: {project}[/green]")

        elif args.command == "edit-task":
            task = manager.update_task(
                args.task_id,
                args.title,
                args.description
            )
            manager.save_data()
            console.print(
                f"[green]Task updated: {task}[/green]"
            )


        elif args.command == "edit-task":
                    task = manager.update_task(
                        args.task_id,
                        args.title,
                        args.description
                    )
                    manager.save_data()
                    console.print(
                        f"[green]Task updated: {task}[/green]"
                    )
        elif args.command == "list-projects":
            table = Table(title="Projects")
            table.add_column("ID")
            table.add_column("Title")
            table.add_column("Owner")

            projects = manager.list_projects()

            filtered_projects = [
                project for project in projects
                if args.user_id is None
                or project.owner.user_id == args.user_id
            ]

            if not filtered_projects:
                console.print("[yellow]No projects found.[/yellow]")
            else:
                for project in filtered_projects:
                    table.add_row(
                        str(project.project_id),
                        project.title,
                        project.owner.name
                    )

                console.print(table)

        elif args.command == "add-task":
            task = manager.add_task(
                args.title,
                args.description,
                args.project_id
            )
            manager.save_data()
            console.print(f"[green]Task created: {task}[/green]")

        elif args.command == "list-tasks":
            table = Table(title="Tasks", expand=True)
            table.add_column("ID")
            table.add_column("Title")
            table.add_column("Project")
            table.add_column("Status")
            table.add_column("Contributors")

            for task in manager.list_tasks():
                status = "Complete" if task.is_complete else "Pending"
                contributors = ", ".join(
                    user.name for user in task.contributors
                )

                table.add_row(
                    str(task.task_id),
                    task.title,
                    task.project.title,
                    status,
                    contributors
                )

            console.print(table)

        elif args.command == "complete-task":
            task = manager.complete_task(args.task_id)
            manager.save_data()
            console.print(f"[green]Task completed: {task}[/green]")

        elif args.command == "add-contributor":
            task = manager.add_contributor(
                args.task_id,
                args.user_id
            )
            manager.save_data()
            console.print(
                f"[green]Contributor added to task: {task}[/green]"
            )

    except ValueError as error:
        console.print(f"[red]Error: {error}[/red]")


if __name__ == "__main__":
    main()
