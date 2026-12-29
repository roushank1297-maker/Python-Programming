tup = (5, 3, 7, 1, 9)
print(tup)
print(type(tup))
# tup[0] = 10  # This will raise an error because tuples are immutable

print(tup[0])  # Accessing the first element of the tuple
print(tup[1])  # Accessing the second element of the tuple
print(tup[2])  # Accessing the third element of the tuple
print(tup[3])  # Accessing the fourth element of the tuple
print(tup[4])  # Accessing the fifth element of the tuple
print(len(tup))  # Getting the length of the tuple
print(tup[-3])  # Accessing the third element from the end of the tuple
print(tup[5-3])  # Accessing the third element using positive indexing

if 7 in tup:
    print("Found")
elif 10 in tup:
    print("Found")  
else:
    print("Not Found")