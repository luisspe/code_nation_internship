# Task Manager - A simple command-line application to manage daily tasks
# This program demonstrates Object-Oriented Programming concepts in Python


class Task:
    """
    Represents a single task with a description and completion status.
    Each task starts as not completed by default.
    """

    def __init__(self, description):
        # Store the task description provided by the user
        self.description = description
        # All new tasks start as incomplete
        self.completed = False

    def mark_complete(self):
        """Marks this task as completed."""
        self.completed = True

    def __str__(self):
        """
        Returns a string representation of the task.
        Shows [X] if completed, [ ] if pending.
        """
        status = "[X]" if self.completed else "[ ]"
        return f"{status} {self.description}"


class TaskManager:
    """
    Manages a collection of tasks.
    Provides methods to add, view, complete, and delete tasks.
    """

    def __init__(self):
        # Initialize an empty list to store all tasks
        self.tasks = []

    def add_task(self, description):
        """
        Creates a new task with the given description and adds it to the list.
        """
        new_task = Task(description)
        self.tasks.append(new_task)
        print(f"Task added: '{description}'")

    def view_tasks(self):
        """
        Displays all tasks with their index numbers and completion status.
        If there are no tasks, shows a message indicating the list is empty.
        """
        if not self.tasks:
            print("No tasks in the list. Add some tasks to get started!")
            return

        print("\n--- Your Tasks ---")
        for index, task in enumerate(self.tasks, start=1):
            print(f"{index}. {task}")
        print("------------------\n")

    def complete_task(self, index):
        """
        Marks a task as completed based on its index number.
        The index should be 1-based (as shown to the user).
        """
        # Convert from 1-based index to 0-based for list access
        actual_index = index - 1

        if actual_index < 0 or actual_index >= len(self.tasks):
            print("Invalid task number. Please try again.")
            return

        task = self.tasks[actual_index]

        # Check if the task is already completed
        if task.completed:
            print(f"Task '{task.description}' is already marked as completed.")
        else:
            task.mark_complete()
            print(f"Task '{task.description}' marked as completed!")

    def delete_task(self, index):
        """
        Removes a task from the list based on its index number.
        The index should be 1-based (as shown to the user).
        """
        actual_index = index - 1

        if actual_index < 0 or actual_index >= len(self.tasks):
            print("Invalid task number. Please try again.")
            return

        # Remove the task and store it to show confirmation
        removed_task = self.tasks.pop(actual_index)
        print(f"Task '{removed_task.description}' has been deleted.")


def display_menu():
    """Shows the main menu options to the user."""
    print("\n===== Task Manager =====")
    print("1. Add a task")
    print("2. View all tasks")
    print("3. Mark task as completed")
    print("4. Delete a task")
    print("5. Exit")
    print("========================")


def get_task_index(manager, action_name):
    """
    Helper function to get a valid task index from the user.
    Shows the current tasks and asks for a number.
    Returns None if the user enters invalid input.
    """
    if not manager.tasks:
        print("No tasks available. Add some tasks first!")
        return None

    # Show tasks so user knows which number to enter
    manager.view_tasks()

    try:
        index = int(input(f"Enter task number to {action_name}: "))
        return index
    except ValueError:
        print("Please enter a valid number.")
        return None


def main():
    """
    Main function that runs the task manager application.
    Contains the main loop that handles user input and menu navigation.
    """
    # Create an instance of TaskManager to manage our tasks
    manager = TaskManager()

    print("Welcome to the Task Manager!")
    print("Use this tool to organize your daily tasks.")

    # Main program loop - keeps running until user chooses to exit
    while True:
        display_menu()

        # Get user choice
        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            # Add a new task
            description = input("Enter task description: ").strip()
            if description:
                manager.add_task(description)
            else:
                print("Task description cannot be empty.")

        elif choice == "2":
            # View all tasks
            manager.view_tasks()

        elif choice == "3":
            # Mark a task as completed
            index = get_task_index(manager, "mark as completed")
            if index is not None:
                manager.complete_task(index)

        elif choice == "4":
            # Delete a task
            index = get_task_index(manager, "delete")
            if index is not None:
                manager.delete_task(index)

        elif choice == "5":
            # Exit the program
            print("Thanks for using Task Manager. Goodbye!")
            break

        else:
            print("Invalid option. Please select a number between 1 and 5.")


# Entry point of the program
# This ensures main() only runs when the script is executed directly
if __name__ == "__main__":
    main()
