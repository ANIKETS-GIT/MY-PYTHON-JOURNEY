# WAP to Check if a list is a palindrome (reads the same forwards and backwards).

list = [1,2,3,2,1]

list_copy = list.copy()

list_copy = list.reverse()

if(list_copy == list):

    print("List is a Palindrome")

else:

    print("list is not a palindrome")

