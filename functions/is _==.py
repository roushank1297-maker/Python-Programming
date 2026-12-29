# first example
# a = 4          
# b = "4"

# second example
# a = [1, 2, 43]
# b = [1, 2, 43]

# Third example
a = 3
b = 3

print(a is b)  # Exact location of object in memory
print(a == b)  # value

c = None
d = None

print(c is d)  # exact location of object in memory
print(a is None)  # exact location of object in memory

print(c == d)