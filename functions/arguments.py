# def average(a=3, b=5):
#     print("The average is ", (a+b)/2)

# average(b = 15)

def average(*numbers):
    # print(type(numbers))
    sum = 0
    for i in numbers:
        sum += i
#     print("Average is: ", sum / len(numbers))
    return sum / len(numbers)

# average(5,6,1)
c = average(3,5,7)
print(c)