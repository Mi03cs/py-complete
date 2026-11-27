n=int(input("Enter Number of stars pattern u wnat to print"))

# print a Table in simple order
print("Table in simple order")
for i in range(1, 11):
    print(f"{n} * {i} = {n*(i)}")

print('\n')

# PRINT A TABLE IN REVERSE ORDER
print("Table in reverse order")
for i in range(1, 11):
    print(f"{n} * {11-i} = {n*(11-i)}")