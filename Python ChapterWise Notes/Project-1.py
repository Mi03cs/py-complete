'''
1= snake
-1=water
0=gun
'''
import random
c=random.choice([1, -1, 0])
you=input("Enter Your choice: ")
udict={"s":1, "w":-1, "g":0}
rdict={1:"snake", -1:"water", 0:"gun"}
u=udict[you]
if (u==0 or u==1 or u==-1):
    pass
else:
    print("u enter a wrong parameter")
print(f"you entered {rdict[u]}\nComputer entered {rdict[c]}")
if (c==u):
    print("Match Draw")
'''
else:
    if (c==-1 and u==1): # c-u=-1-1=-2 yw
        print("You Win")
    elif (c==-1 and u==0): # c-u=-1-0=-1 yl
        print("computer Win")
    elif (c==1 and u==-1): # c-u=1--1=2 yl
        print("Computer wins")
    elif (c==1 and u==0): # c-u=1--0=1 yw
        print("You Win")
    elif (c==0 and u==-1): # c-u=0--1=1 yw
        print("you wins")
    elif (c==0 and u==1): # c-u=0-1=-1 yl
        print("Computer wins")
    else:
        print("Some error in code")
        '''
# advance logic of math calcyulation according to pattern
if (c-u==-2 or c-u==1):
    print("you win")
elif (c-u==2 or c-u==-1):
    print("Computer win")
else:
    print("Some error in code")    
