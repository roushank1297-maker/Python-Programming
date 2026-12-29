f = open("roshu.txt")
# print(f.tell())
print(f.readline())
# print(f.tell())
f.seek(0)
print(f.readline())
# print(f.tell())


# Second example
with open('rosu.txt', 'r') as f:
    print(type(f))
    f.seek(10)
    data = f.read(5)