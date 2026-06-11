import csv


# class task to show tasks
class Task:
    def __init__(self, name, description, priority):
        self.name = name
        self.description = description
        self.priority = priority

    def __str__(self):
        return f"name: {self.name} , description: {self.description} , priority: {self.priority}"


# class to manage the to-do list
class ToDoList:
    def __init__(self, filename="tasks.csv"):
        self.tasks = []
        self.filename = filename
        self.load_tasks()

    # add task
    def add_task(self, task):
        self.tasks.append(task)
        self.save_tasks()

    # remove task
    def remove_task(self, index):
        if 0 <= index < len(self.tasks):
            del self.tasks[index]
            self.save_tasks()
            print("task removed successfully.")
        else:
            print("invalid task number.")

    # show tasks
    def show_tasks(self):
        if not self.tasks:
            print("no tasks to show.")
            return

        print("\nlist of tasks:")
        for i, task in enumerate(self.tasks, start=1):
            print(f"{i}. {task}")

    # save tasks to CSV file
    def save_tasks(self):
        with open(self.filename, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow(["Name", "Description", "Priority"])

            for task in self.tasks:
                writer.writerow(
                    [task.name, task.description, task.priority]
                )

    # load tasks from CSV file
    def load_tasks(self):
        try:
            with open(self.filename, mode="r", encoding="utf-8") as file:
                reader = csv.reader(file)

                next(reader)  # skip the header row

                for row in reader:
                    if len(row) == 3:
                        task = Task(row[0], row[1], row[2])
                        self.tasks.append(task)

        except FileNotFoundError:
            pass


# main menu
def main():
    todo = ToDoList()

    while True:
        print("\n===== To-Do List Manager =====")
        print("1. Add Task")
        print("2. Remove Task")
        print("3. Show Tasks")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Task name: ")
            description = input("Description: ")
            priority = input("Priority (high/medium/low): ")

            task = Task(name, description, priority)
            todo.add_task(task)

            print("Task added successfully.")

        elif choice == "2":
            todo.show_tasks()

            try:
                index = int(input("Enter the task number to remove: ")) - 1
                todo.remove_task(index)
            except ValueError:
                print("Invalid input. Please enter a valid task number.")

        elif choice == "3":
            todo.show_tasks()

        elif choice == "4":
            print("Exiting the program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 4.")


if __name__ == "__main__":
    main()