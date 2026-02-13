# Import functions from task_manager.task_utils package
from task_manager.task_utils import add_task, mark_task_as_complete, view_pending_tasks, calculate_progress, tasks


# Define the main function
def main():
    while True:
        print("\n" + "=" * 40)
        print("Task Management System")
        print("=" * 40)
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        print("=" * 40)
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == "1":
            # Add Task
            print("\n--- Add New Task ---")
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            due_date = input("Enter due date (YYYY-MM-DD): ")
            add_task(title, description, due_date)
            
        elif choice == "2":
            # Mark Task as Complete
            print("\n--- Mark Task as Complete ---")
            if not tasks:
                print("No tasks available.")
            else:
                print("Current tasks:")
                for i, task in enumerate(tasks):
                    status = "Completed" if task["completed"] else "Pending"
                    print(f"{i}. {task['title']} - ({status})")
                
                try:
                    index = int(input("Enter task index to mark as complete: "))
                    mark_task_as_complete(index)
                except ValueError:
                    print("Error: Please enter a valid number.")
                    
        elif choice == "3":
            # View Pending Tasks
            print("\n--- Pending Tasks ---")
            view_pending_tasks()
            
        elif choice == "4":
            # View Progress
            print("\n--- Task Progress ---")
            completed, total, progress = calculate_progress()
            print(f"Total Tasks: {total}")
            print(f"Completed Tasks: {completed}")
            print(f"Pending Tasks: {total - completed}")
            print(f"Progress: {progress:.2f}%")
            
        elif choice == "5":
            print("Exiting the program...")
            break
            
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

