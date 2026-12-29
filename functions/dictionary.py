d1 = ()
print(type(d1))
d2 = {"Ram" : "aam", "shyam" : "imli", "Roshu" : {"B" : "maggie", "L" : "roti", "D" : "chicken"}}
print(d2["Ram"])
print(d2["Roshu"])

d2["Ravi"] = "Junk food"
d2[420] = "Kababs"
print(d2.copy())

d3 = d2
del d3["Ram"]
print(d2)


# Second example
info = {'name':'roshu', 'age':19, 'eligible':True}
print(info)
print(info.keys)
print(info.values())

for key in info.keys():
    print(f"The value corresponding to the key {key} is {info[key]}")

print(info.items())