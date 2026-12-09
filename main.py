PRIORITY_ORDER = {"HIGH": 1, "MEDIUM": 2, "LOW": 3}


class Task:
    def __init__(self, task_id, title, priority="MEDIUM"):
        self.task_id = task_id
        self.title = title
        self.priority = priority.upper()
        self.is_completed = False

    def mark_completed(self):
        if self.is_completed:
            return False
        self.is_completed = True
        return True

    def display(self):
        status = "DONE" if self.is_completed else "PENDING"
        return f"[{self.task_id}] ({self.priority}) {self.title} - {status}"


class TaskManager:
    def __init__(self):
        self.tasks = {}
        self._next_id = 1

    def add_task(self, title, priority="MEDIUM"):
        clean_priority = priority.strip().upper()
        if clean_priority not in PRIORITY_ORDER:
            return None, "Priority must be HIGH, MEDIUM, or LOW."

        task_id = self._next_id
        self._next_id += 1
        task = Task(task_id, title.strip(), clean_priority)
        self.tasks[task_id] = task
        return task, f"Task #{task_id} added with {clean_priority} priority."

    def list_tasks(self, sort_by_priority=False, only_pending=False):
        items = list(self.tasks.values())
        if only_pending:
            items = [t for t in items if not t.is_completed]
        if sort_by_priority:
            items.sort(key=lambda t: (PRIORITY_ORDER.get(t.priority, 99), t.task_id))
        else:
            items.sort(key=lambda t: t.task_id)
        return items

    def complete_task(self, task_id):
        task = self.tasks.get(task_id)
        if not task:
            return False, f"Task #{task_id} not found."
        if task.mark_completed():
            return True, f"Task #{task_id} marked as DONE."
        return False, f"Task #{task_id} is already completed."

    def delete_task(self, task_id):
        if task_id not in self.tasks:
            return False, f"Task #{task_id} not found."
        removed = self.tasks.pop(task_id)
        return True, f"Deleted task #{task_id}: '{removed.title}'."


def get_valid_task_id(prompt="Enter Task ID: "):
    while True:
        try:
            task_id = int(input(prompt))
            if task_id > 0:
                return task_id
            print("Task ID must be a positive number.")
        except ValueError:
            print("Invalid input! Please enter a numeric Task ID.")


def show_menu():
    print("\n=== Task and Priority Manager ===")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. View Pending Tasks (Sorted by Priority)")
    print("4. Mark Task as Completed")
    print("5. Delete Task")
    print("6. Exit")


def run_task_manager():
    manager = TaskManager()

    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            title = input("Enter task title: ").strip()
            if not title:
                print("Task title cannot be empty.\n")
                continue

            priority = input("Enter priority (HIGH / MEDIUM / LOW) [default MEDIUM]: ").strip()
            if not priority:
                priority = "MEDIUM"

            _, message = manager.add_task(title, priority)
            print(f"{message}\n")

        elif choice == "2":
            tasks = manager.list_tasks(sort_by_priority=False, only_pending=False)
            if not tasks:
                print("\nNo tasks found.")
            else:
                print("\n--- All Tasks ---")
                for task in tasks:
                    print(f"  {task.display()}")

        elif choice == "3":
            tasks = manager.list_tasks(sort_by_priority=True, only_pending=True)
            if not tasks:
                print("\nNo pending tasks.")
            else:
                print("\n--- Pending Tasks (By Priority) ---")
                for task in tasks:
                    print(f"  {task.display()}")

        elif choice == "4":
            task_id = get_valid_task_id("Enter Task ID to mark completed: ")
            _, message = manager.complete_task(task_id)
            print(f"{message}\n")

        elif choice == "5":
            task_id = get_valid_task_id("Enter Task ID to delete: ")
            _, message = manager.delete_task(task_id)
            print(f"{message}\n")

        elif choice == "6":
            print("Exiting Task and Priority Manager.")
            break

        else:
            print("Invalid choice! Please select 1 to 6.\n")


if __name__ == "__main__":
    run_task_manager()
