n=int(input("Enter No to Print Table: "))
table=[n*i for i in range(1, 11)]
print(table)

with open("mytable.txt", "w") as w:
    w.write(str(table))

with open("mytable.txt", "r") as r:
    print(r.read())

print("Table Readed from generated list")