from typing import List
mylist: list[int]=[1,2,3,4,5,6,7]
print("we have to print third, fifth and seventh element form list")
for i, item in enumerate(mylist):
    if (i==2 or  i==4 or i==6):
        print(f" index is {i} and value in list are {item}")