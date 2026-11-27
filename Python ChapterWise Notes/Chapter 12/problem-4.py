a=int(input("Enter First Numebr: "))
b=int(input("Enter Second Number: "))
try:
    print(f"{a} / {b} = ", end="")
    print(a/b)
except ZeroDivisionError as z:
    print("Infinite")
finally:
    print("Now progrm gona end")