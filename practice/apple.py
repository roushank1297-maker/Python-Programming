apples = int(input("Enter the number of apples\n"))
max = int(input("Enter the maximum number to check\n"))
min = int(input("Enter the minimum number to check\n"))

for i in range(min, max + 1):
    if apples % i == 0:
        print(f"{i} is a divisor of {apples}")
    else:
        print(f"{i} is not a divisor of {apples}")