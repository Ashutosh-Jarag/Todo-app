from supabase import create_client, Client 
from dotenv import load_dotenv
load_dotenv()
import os


url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
supabase:Client = create_client(url, key)



# Function to add tasks
def add_task(task):
    """
    This function adds a task to the database.

    Parameters:
        - task (str): The task to be added.

    returns:
        None
    
    """
    supabase.table("todos").insert({
        "task": task, 
        "is_done": False
    }).execute()
    print(f"✅ Task added: {task}")


 # Function to view all tasks  
def view_tasks():
    """
    This function views all tasks from the database.

    Parameters:
        None

    returns:
        None
    """ 
    result = supabase.table("tasks").select("*").execute()
    for item in result.data:
        status = "✅" if item["is_done"] else "❌"
        print(f"{item['id']}. {item['task']} [{status}]")




# Function to mark a task as done
def mark_done(task_id):
    """
    This function marks a task as done in the database.

    Parameters:
        - task_id (int): The id of the task to be marked as done.

    returns:
        None
    """
    response = supabase.table("todos").update({"is_done": True}).eq("id", task_id).execute()
    if response.data and len(response.data) > 0:
        print(f"✔️ Task {task_id} marked as done!")
    else:
        print(f"⚠️ Task with ID {task_id} not found.")



# Function to delete a task
def delete_task(task_id):
    """
    This function deletes a task from the database.

    Parameters:
        - task_id (int): The id of the task to be deleted.

    returns:
        None
    """
    response = supabase.table("todos").delete().eq("id", task_id).execute()
    if response.data and len(response.data) > 0:
        print(f"🗑️ Task {task_id} deleted!")
    else:
        print(f"⚠️ Task with ID {task_id} not found.")

# Function to update a task
def update_task(task_id, new_task):
    """
    This function updates a task in the database.
    
    Parameters:
        - task_id (int): The id of the task to be updated.
        - new_task

    returns:
        None
    """
    supabase.table("todos").update({
        "task": new_task
    }).eq("id", task_id).execute()
    print(f"✏️ Task {task_id} updated!")


# Menu

def menu():
    while True:
        print("\nMenu:")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Done")
        print("4. Delete Task")
        print("5. Update Task")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            task = input("Enter the task: ")
            add_task(task)

        elif choice == "2":
            view_tasks()
        
        elif choice == "3":
            task_id = int(input("Enter the task ID to mark as done: "))
            mark_done(task_id)

        elif choice == "4":
            task_id = int(input("Enter the task ID to delete: "))
            delete_task(task_id)

        elif choice == "5":
            task_id = int(input("Enter the task ID to update: "))
            new_task = input("Enter the new task description: ")
            update_task(task_id, new_task)

        elif choice == "6":
            break

        else:
            print("Invalid choice! Please try again.")
        

if __name__ == "__main__":
    menu()