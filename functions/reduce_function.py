from functools import reduce

# list = [1,2,3,4]
# num = 0
# for i in list:
#     num = num + 1
# print(num)

list = [1,2,3,4]
num = reduce(lambda x,y:x+y, list)
print(num)

