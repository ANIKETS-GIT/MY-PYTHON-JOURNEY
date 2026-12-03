# 2. Email Validator

# Take an email and check:
# exactly one @ (count)
# it does not start or end with @ (indexing: email[0], email[-1])
# there is a . somewhere after the @ (find)
# there are no spaces

email = input("enter your email:  ")

if(email.count("@")==1):

    if(email.startswith("@") !=True and email.endswith("@") != True):

        if email.find("@") < email.find("."):

            if(email.count(" ")==0):

                print("This email is valid")

            else:
                print("rejected: too many spaces")

        else:
            print("rejected: has too many .")

    else:
        print("rejected: starts or ends with @")

else:
    print("rejected: too many @")

