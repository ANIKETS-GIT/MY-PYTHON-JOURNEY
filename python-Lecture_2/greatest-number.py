# wap to find greatest of 3 numbers entered by the user.

a = int(input("enter your number: "))
b = int(input("enter your number: "))
c = int(input("enter your number: "))

if(a>b and a>c):
    print("greatest number is:",a)

elif(b>c):
    print("greatest number is:",b)

else:
    print("greatest number is:",c)


