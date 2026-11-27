from random import randint
target=randint(1,10)
a=0
guess=0
while(a!=target):
    guess+=1
    n=int(input("Enter Number from user: "))
    if (n>target):
        print("Vlaue are greater")
    elif (n<target):
        print ("Value are less")
    else:
        print(f"Value are equal to target value and the no of attemps to guess values are {guess}")
        break
