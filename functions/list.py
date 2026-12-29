grocery = ("Harpic", "vim bar", "deodrant", "Bhindi", "Lollypop", 56)
print(grocery)
print(grocery[5])

numbers = [2, 7, 9, 11, 3]
print(numbers[2])

numbers.sort()
print(numbers)

numbers.reverse()
print(numbers)

print(numbers[1:4])
print(len(numbers))
print(max(numbers))
print(min(numbers))

numbers.append(20)  # Add last
numbers.append(24)
print(numbers)

numbers.insert(2, 50)   # Add 50 after 7
print(numbers)

numbers[1] = 80  #Replace 7 and write 80
print(numbers)

numbers.pop()  #Remove numbers
print(numbers)

tp = (1, 2, 3)
print(tp)
tp = (1,)
print(tp)

a = 1
b = 8
a, b = b, a    # Swap number
print(a, b)  