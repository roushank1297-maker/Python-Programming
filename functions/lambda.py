# Lambda funcctions or anonymous functions
def add(a, b):
    return a + b
# minus = lambda x, y: x-y

def minus(x, y):
    return x-y
print(minus(9,4))

def a_first(a):
    return a[1]
a = [[1, 14], [5, 6], [8, 23]]
# a.sort(key = a_first)
a.sort(key = lambda x:x[1])
print(a)



# Second example
def double(x):
    return x*2

double = lambda x: x*2
cube = lambda x: x*x*x
avg = lambda x, y, z: (x + y + z) / 3

print(double(5))
print(cube(5))
print(avg(3, 5, 7))