"""
Iterable - __iter__() or __getitem__()
Iterator - __next__()
Iteration - 
"""

def gen(n):
    for i in range(n):
        yield i

for i in range(18):
    print(i)

g = gen(2345678912346789)
print(g)

g = gen(4)
print(g.__next__())
print(g.__next__())
print(g.__next__())
print(g.__next__())

r = "roshu"
ier = iter(r)
print(ier.__next__())
print(ier.__next__())
print(ier.__next__())

# print(r[0])
# print(iter(r))
for c in r:
    print(c)



# Second example
def my_generator():
    for i in range(500):
        yield i

gen = my_generator()
# print(next(gen))
# print(next(gen))
# print(next(gen))

for j in gen:
    print(j)