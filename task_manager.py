# 1. Task Manager (To-Do List)

# Start with this list:

# python
# tasks = ["email client", "write report", "team meeting"]

# Do these steps in order:

# Add "code review" to the end.
# Insert "standup" at the very beginning (position 0).
# Remove "write report".
# Remove the last task using pop() and store it in a variable called completed.
# Print tasks, then print completed.

tasks =  ["email client", "write report", "team meeting"]

tasks.append("code review")

tasks.insert(0,"standup")

tasks.remove("write report")

completed = tasks.pop(3)

print(tasks)
print(completed)





