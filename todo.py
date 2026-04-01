#!/usr/bin/env python3
"""Simple interactive CLI to-do app."""

tasks = []

def display_menu():
    """Display the main menu."""
    print("\n--- To-Do App ---")
    print("1. Add task")
    print("2. List tasks")
    print("3. Remove task")
    print("4. Exit")
    print("-" * 20)


def add_task():
    """Add a new task to the list."""
    task = input("Enter task description: ").strip()
    if task:
        tasks.append(task)
        print(f"✓ Task '{task}' added!")
    else:
        print("Task cannot be empty.")


def list_tasks():
    """Display all tasks."""
    if not tasks:
        print("\nNo tasks yet. Your to-do list is empty!")
        return
    
    print("\n--- Your Tasks ---")
    for idx, task in enumerate(tasks, 1):
        print(f"{idx}. {task}")


def remove_task():
    """Remove a task from the list."""
    if not tasks:
        print("\nNo tasks to remove.")
        return
    
    list_tasks()
    try:
        task_num = int(input("\nEnter task number to remove: "))
        if 1 <= task_num <= len(tasks):
            removed_task = tasks.pop(task_num - 1)
            print(f"✓ Task '{removed_task}' removed!")
        else:
            print(f"Invalid task number. Please enter a number between 1 and {len(tasks)}.")
    except ValueError:
        print("Please enter a valid number.")


def main():
    """Main application loop."""
    print("Welcome to the To-Do App!")
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == "1":
            add_task()
        elif choice == "2":
            list_tasks()
        elif choice == "3":
            remove_task()
        elif choice == "4":
            print("\nGoodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")


if __name__ == "__main__":
    main()
