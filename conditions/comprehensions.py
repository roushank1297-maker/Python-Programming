# ls = []
# for i in range(100):
#     if i % 3 == 0:
#         ls.append(i)

ls = [i for i in range(100) if i % 3 == 0]
print(ls)

dict1 = {i : f"item{i}" for i in range(100)}
print(dict1)

dresses  = {dress for dress in ["dress1", "dress2", "dress1", "dress2", "dress1", "dress2",]}
print(dresses)

print(type(dresses))

# evens = (i for in range(100) if i % 2 == 0 )
# print(evens.__next__())
# for item in evens:
#     print(item)