tasks = {}

num_tasks = int(input("Number of tasks: "))

for i in range(num_tasks):
    task_name = input("Enter task name: ")
    
    tasks[task_name] = []
    
    dep_count = int(input(f"How many dependencies for {task_name}? "))
    
    for i in range(dep_count):
        dep = input(f"Enter dependency {i+1}: ")
        tasks[task_name].append(dep)

print("TASK STRUCTURE:")
for task, deps in tasks.items():
    print(task, "->", deps)

print("INITIAL TASKS (no dependencies):")
initial_tasks = []
for task, deps in tasks.items():
    if len(deps) == 0:
        print(task)
        initial_tasks.append(task)

if len(initial_tasks) == 0:
    print("None")

completed = set()
execution_order = []

while len(completed) < len(tasks):
    progress = False
    
    for task, deps in tasks.items():
        if task not in completed:
            can_execute = True
            
            for dep in deps:
                if dep not in completed:
                    can_execute = False
                    break
            
            if can_execute:
                execution_order.append(task)
                completed.add(task)
                progress = True
    
    if not progress:
        break

print("EXECUTION ORDER:")

if len(execution_order) == 0:
    print("No task can be started.")
else:
    for i in range(len(execution_order)):
        print(f"Step {i+1}: {execution_order[i]}")

if len(completed) == len(tasks):
    print("ALL TASKS COMPLETED SUCCESSFULLY")
else:
    print("ERROR: Circular dependency ")
    print("These tasks could not be completed:")
    for task in tasks:
        if task not in completed:
            print(task)
