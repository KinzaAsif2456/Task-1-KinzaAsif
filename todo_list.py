my_tasks = []
while True:
    task =input("Enter a task (type done to stop): ")
    if task.lower() == "done":
        break
    if task.strip() == "":          
        print("Task cannot be empty!")
        continue
    my_tasks.append(task)
if my_tasks:
    print("\nYour Tasks:")
    for i, task in enumerate(my_tasks, 1):
        print(f"{i}. {task}")
else:
    print("No tasks added!")