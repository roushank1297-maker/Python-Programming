s = set()
print(type(s))

s_from_list = set([1, 2, 3])
print(s_from_list)
print(type(s_from_list))

s.add(4)
s.add(5)
print(s)

s1 = s.union((4,5,6))
print(s, s1)

s1 = s.intersection({4,5,6})
print(len(s))

s2 = {7, 8}
print(s.isdisjoint(s2))

s.remove(4)
print(s)



# Second example
s = {2, 4, 5, 6, 7}
print(s)

info = {"name": "Roshu", "age": 20, "city": "Gaya"}
print(info)

roshu = set()
print(type(roshu))

for value in info:
    print(value)  # This will print the keys of the dictionary



s1 = {1, 2, 3}
s2 = {3, 4, 5}
print(s1.union(s2))  # Union of two sets
s3 = s1 & s2  # Intersection
print(s3)
print(s1,s2)
print(s1.isdisjoint(s2))  # Check if two sets are disjoint
print(s1.issubset(s2))  # Check if s1 is a subset of s2
