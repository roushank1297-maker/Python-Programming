marks = [3,4,5,6, "Roshu", True]
print(marks)
print(type(marks))
print(marks[0])
print(marks[1])
print(marks[2])
print(marks[3])
print(marks[4])
print(marks[5])

print(len(marks))
print(marks[-3])  # Negative index
print(marks[5-3]) # positive index
print(marks[0:3]) # Slicing
print(marks[1:4:2])  # Slicing
print(marks[0:len(marks):2])  # Slicing

if "Roshu" in marks:
    print("Found")
else:
    print("Not Found")


list = [i*2 for i in range(5)] 
print(list)
