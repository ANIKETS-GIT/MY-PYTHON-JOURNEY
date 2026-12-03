# 3. Employee ID Card Generator

# Take a full name (first and last name separated by one space). 
# Use find(" ") and slicing to split it into first and last name. 

# Then:
# Capitalize both names
# Build a username: first name + . + first letter of last name, e.g. aniket.k
# Reject the name if no space is found, or if the username is shorter than 5 characters
# Otherwise print an ID card using \n and \t:

full_name = input("enter your full name: ")

if full_name.count(" ") == 1:

    space = full_name.find(" ")
    first_name = full_name[0:space]
    last_name = full_name[space + 1:]

    user_name = first_name + "." + last_name[0]

    if len(user_name) >= 5:
        print("ID CARD")
        print("Name:\t\t", first_name.capitalize() + " " + last_name.capitalize())
        print("Username:\t", user_name)

    else:
        print("rejected: username too short")

elif full_name.count(" ") == 0:
    print("Invalid: last name missing")

else:
    print("rejected: too many spaces")

    




















