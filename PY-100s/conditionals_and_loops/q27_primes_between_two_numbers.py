start = int(input("Enter start number: "))
end = int(input("Enter end number: "))
for num in range(start, end + 1):
    if num > 1:
        is_prime = True
        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            print(num)

"""
I took a start and end number from the user.
For every number in that range I checked if it had any divisor other than 1 and itself.
If it had none, I printed it as a prime number.
"""
