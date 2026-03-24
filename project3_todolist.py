#=======PROJECT GOAL=========
#TO MAKE A TO-DO LIST APP USING PYTHON,
#NORMAL FUNCTIONS SUCH AS LOOPS ,FUNCTIONS,CONDITIONS,AND FILE HANDLING.

tasks = []

def show_tasks():
    if len(tasks) == 0 :
        print("no tasks to show")
    else:
        print("\n your  tasks are :")
        for index, task in enumerate(tasks):
            status = "done" if task["done"] else "not done"
            print(f"{index + 1} . {task['task']} - {status}")

def add_task():
    task_name = input("Enter a task :")
    tasks.append({"task": task_name, "done": False})
    print(f" Task {task_name} added !")

def mark_done():
    show_tasks()
    choice =int(input("enterr task number to mark as done :"))
    if 0 < choice <= len(tasks):
        tasks[ choice -1]["done"] = True
        print(f"task  '{tasks[choice -1]['task']}' marked as done ")
def delete_a_task():
    show_tasks()
    choice = int(input("enter a task to delete"))
    if 0 < choice <=len(tasks):
        removed_task =tasks.pop(choice -1)
        print(f"Task'{removed_task['task']}' deleted! ")

while True:
    print("\n welcome to the to do list")
    print("1. Show tasks")
    print("2. Add task")
    print("3. Mark task as done")
    print("4. Delete task")
    print("5. Exit")

    choice  = int(input("Enter your choice: "))

    if choice == 1:
        show_tasks()
    elif choice == 2:
        add_task()
    elif choice == 3:
        mark_done()
    elif choice == 4:
        delete_a_task()
    elif choice == 5:
        print("Goodbye!")
        break   
    else:
        print("invalid choice! Please try again.")
    
        
        

        

    

