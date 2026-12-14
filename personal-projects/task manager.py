tasks=[
    {"title":"study python","completed":False},
    {"title":"Read a book","completed":True},
        {"title":"Learning English","completed":False}
]
def add_new_task(add_task):
    input_task_title = input("Enter a new task: ")
    new_task = {"title":input_task_title, "completed": False}
    add_task.append(new_task)
def my_task(status):
    if status :
        return "completed"
    else:
       return "Not completed"
def my_task_report(report_task):
    for number,task in enumerate(report_task,start=1):
        title = task["title"]
        status_my_task = task["completed"]
        result = my_task(status_my_task)
        print(f"{number}.{title}-{result}")
def task_summary(report_task):
    completed_task = sum(task["completed"]for task in report_task)
    not_completed_task=len(report_task)-completed_task
    print(f"the number tasks completed are: {completed_task}")
    print(f"the number tasks is:{len(report_task)}")
    print(f"the number tasks not completed are: {not_completed_task}")
def complete_task(change_status):
    number_task= int(input("Enter the number task:"))
    if number_task in range(1,len(change_status)+1):
        change_status[number_task - 1]["completed"]=True
        return True
    return False
def delete_task(report_task):
    number_task= int(input("Enter the number task:"))
    if number_task in range(1, len(report_task) + 1):
         report_task.pop( number_task-1)
         return True
    return False
def search_task(report_task):
    search_title=input("Enter task title:").lower()
    found = False
    for task in report_task:
        if search_title==task["title"].lower():
            print("Task found!")
            print(f"Title: {task["title"]}")
            status_my_task = task["completed"]
            result= my_task(status_my_task)
            print(f"Status: {result}")
            found = True
            break
    return found
def edit_task(edit_title):
    number_task= int(input("Enter the number task:"))
    if number_task in range(1,len(edit_title)+1):
        enter_new_title = input("Enter new title:")
        edit_title[number_task - 1]["title"]= enter_new_title
        return True
    return False
print("===================my task===================")
user_choice=""
while user_choice!="0":
    print("1.Add New Task\n2.Show All Task\n3.Task Summary\n4.Complete Task\n5.Delete Task\n6.Search Task\n7.Edit Task\n0.Exit")
    user_choice=input("Enter your choice:")
    if user_choice=="1":
        add_new_task(tasks)
        print("Task added successfully!")
    elif user_choice=="2":
        my_task_report(tasks)
    elif user_choice == "3":
        task_summary(tasks)
    elif user_choice == "4":
        if complete_task(tasks):
            print("success!")
        else:
            print("Invalid task number!")
    elif user_choice=="5":
        if delete_task(tasks):
            print("Task deleted successfully!")
        else:
            print("Invalid task number!")

    elif user_choice == "6":
        if not search_task(tasks):
            print("Task not found")
    elif user_choice == "7":
        if edit_task(tasks):
            print("Task update successfully!")
        else:
            print("Invalid task number!")
    elif user_choice == "0":
        print("Goodbye!")
    else:
        print("Invalid choice!")

















