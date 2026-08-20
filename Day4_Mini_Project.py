# DAY 4: Mini-Project - Simple To-Do List Manager
# This program combines EVERYTHING you learned: Lists, Functions, Loops, and Error Handling.

# Global list to store tasks (starts empty)
tasks = []

# --- Function Definitions ---

def view_tasks():
    """Displays all current tasks with numbers."""
    if not tasks:  # Check if the list is empty
        print("\n📭 Your to-do list is empty. Time to relax or add a task!")
    else:
        print("\n----- Your To-Do List -----")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")
        print("----------------------------")

def add_task():
    """Adds a new task to the list."""
    new_task = input("Enter the task you want to add: ").strip()  # .strip() removes extra spaces
    if new_task == "":  # Prevent adding empty tasks
        print("❌ Task cannot be empty. Please try again.")
    else:
        tasks.append(new_task)
        print(f"✅ Task '{new_task}' added successfully!")

def delete_task():
    """Deletes a task based on its number."""
    view_tasks()  # Show current tasks first so the user knows which number to pick
    if not tasks:  # If the list is empty, we can't delete anything
        return
    
    try:
        task_number = int(input("Enter the number of the task to delete: "))
        if 1 <= task_number <= len(tasks):
            removed_task = tasks.pop(task_number - 1)  # pop removes by index
            print(f"🗑️ Task '{removed_task}' deleted successfully!")
        else:
            print(f"❌ Invalid number. Please choose a number between 1 and {len(tasks)}.")
    except ValueError:
        # This catches errors if the user types letters instead of numbers
        print("❌ Invalid input. Please enter a valid number.")

# --- Main Program Loop ---

print("🚀 Welcome to the Simple To-Do List Manager!")

while True:
    # Display menu options
    print("\n📌 Menu:")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Exit")
    
    # Get user choice with error handling
    try:
        choice = int(input("Enter your choice (1-4): "))
    except ValueError:
        print("❌ Please enter a number (1, 2, 3, or 4).")
        continue  # Skip the rest of the loop and ask again

    # Route the user to the correct function based on their choice
    if choice == 1:
        view_tasks()
    elif choice == 2:
        add_task()
    elif choice == 3:
        delete_task()
    elif choice == 4:
        print("👋 Exiting the program. Goodbye!")
        break  # Breaks out of the infinite while loop
    else:
        print("❌ Invalid choice. Please choose 1, 2, 3, or 4.")