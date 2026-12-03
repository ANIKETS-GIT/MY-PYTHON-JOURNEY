# 1. File Upload Validator
# A website accepts only .pdf, .png or .jpg files. 
# Take a filename from the user and check, in this order (nested):
                               # the extension is valid (endswith)
                               # if valid, the name has no spaces (count)
                               # if no spaces, the length is at least 5 (len)


file = input("enter your file name: ")

if (file.endswith(("pdf","jpg","png"))):
   
    if(file.count(" ") == 0):
     
        if (len(file) >= 5):
            print("This file is valid")

        else:
            print("rejected: file name is short")

    else:
        print("rejected: file name has spaces")

else:
    print("rejected: invalid file type")





    




 

