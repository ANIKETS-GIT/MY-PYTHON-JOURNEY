# Problem 3: Server Status Report (Tuple)

# A monitoring tool gives you this tuple:

# python
# statuses = ("UP", "DOWN", "UP", "UP", "DOWN", "UP", "MAINTENANCE")

# Do these steps in order:

# Print how many servers are "UP" and how many are "DOWN" (use count).
# Print the position of the first "DOWN" server (use index).
# Print the first three statuses (slicing).
# Use if / elif / else to print:
# Critical if there are 2 or more "DOWN" servers
# Warning if there is exactly 1
# All good if there are 0

statuses = ("UP", "DOWN", "UP", "UP", "DOWN", "UP", "MAINTENANCE")

counts_up = (statuses.count("UP"))
print("counts_up: ",counts_up)

counts_down = (statuses.count("DOWN"))
print("counts_down: ",counts_down)

first_down = statuses.index("DOWN")
print("first_down: ",first_down)

print(statuses[0:3])

if(counts_down >= 2):
    print("critical")

elif(counts_down == 1):
    print("warning")

else:
    print("all good")


