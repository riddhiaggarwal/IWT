a=int(input("enter 1st number"))
b=int(input("enter 2nd number"))
print("press 1 for addition")
print("press 2 for subtraction")
print("press 3 for multiplication")
print("press 4 for division")
print("press 5 for remainder")
choice=int(input("give choice"))
if choice==1:
    sum=a+b
    print("ADDITION IS ",sum)
elif choice==2:
    minus=a-b
    print("SUBTRACTION IS",minus)
elif choice==3:
    multiply=a*b
    print("MULTIPLICATION IS ",multiply)
elif choice==4:
    divide=a//b
    print("DIVISION IS",divide)
elif choice==5:
    remainder=a%b
    print("REMAINDER IS",remainder)
else:
    print("you have entered wrong choice")






