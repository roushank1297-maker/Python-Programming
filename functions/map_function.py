# numbers = ["3", "34", "64"]
# numbers = int(map(int, numbers))

# for i in range(len(numbers)):
#     numbers[i] = int(numbers[i])

# numbers[2] = numbers[2] + 1
# print(numbers[2])

# def sq(a):
#     return a*a
# num = [2,3,5,6,8,9,4]
# square = list(map(sq, num))
# print(square)


def square(b):
    return b*b
def cube(b):
    return b*b*b
func = [square, cube]
for i in range(5):
    val = list(map(lambda x:x(i), func))
    print(val)



# Map
def cube(x):
    return x * x * x

print(cube(2))

l = [1, 2, 4, 6, 3, 7]
newl = []
for item in l:
    newl.append(cube(item))

newl = list(map(cube, l))
print(newl)

#Filter
def filter_function(a):
    return a > 2

newnewl = list(filter(filter_function, l))
print(newnewl)