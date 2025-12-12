import os 

FILE_NAME = "tasks.txt"

def load_tasks():

    tasks = []
    if not os.path.exists("tasks.txt"):
        return tasks
    
    with open ("tasks.txt","r")as f:
        for line in f:
           tasks.append(line.strip())
    return tasks


def save_task(task):

   with open("tasks.txt","a") as f:
       f.write(task+ "\n")


def rewrite_file(tasks):
  with open("tasks.txt","w")as f:
        for task in tasks:
            f.write(task + "\n")


def view_tasks(tasks):

    print("\n--- Your To-Do List ---")
    if not tasks:
        print("No tasks yet")
    else:
           for i in range(len(tasks)):
            print(f"{i+1}. {tasks[i]}")    


def delete_task(tasks):

    view_tasks(tasks)
    try:
        num = int(input("Enter the number of the task to delete: "))
    except ValueError:
        print("Invalid input, please enter a number")
        return
    if num < 1 or num>len(tasks):
        print("Invalid task number")
        return
    tasks.pop(num-1)  
    rewrite_file(tasks)

    print("Task deleted.")


# --- Main Execution ---

def main():
    # TODO: Load existing tasks from file into memory at start
    # current_tasks = load_tasks()
    tasks  = load_tasks()
    while True:
        print("\n1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Exit")
        
        choice = input("Choose (1-4): ")

        if choice == '1':
            task = input("Enter task: ")
            tasks.append(task)
            save_task(task)
            # TODO: Add to list AND call save_task()
            
        elif choice == '2':
            view_tasks(tasks)
            pass
            
        elif choice == '3':
            delete_task(tasks)
            pass
            
        elif choice == '4':
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()