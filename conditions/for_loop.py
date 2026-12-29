name = 'roushan'
for i in name:
    print(i)
    if i == "s":
        print("This is something special")

colors = ["Red", "Green", "Blue", "Yellow"]
for x in colors:
    print(colors)

for k in range(5):
    print(k+1)

for k in range(1,5):  # start from 2
    print(k+1)

for k in range(1, 12, 3):
    print(k)


# Second problems
list = [["Roshu", 1], ["Gotu", 2], ["Motu", 3], ["Golu", 4]]
for item in list:
    print(item)

for item, lollypop in list:
    print(item, "and lolly is ", lollypop)

dict = dict(list)
print(dict)

for item in dict:
    print(item)

""" items = [int, float, "Roshu", 5, 3, 6, 8, 9, 30, 21, 78]
for item in items:
    if str(item).isnumeric() and item >= 6:
    print(item) """