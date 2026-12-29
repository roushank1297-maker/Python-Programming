x = 4
print(x)

def hello():
    x = 5
    print(f"The local x is {x}")
    print("hello roshu")

print(f"The global x is {x}")
hello()
print(f"The global x is {x}")


# Second example
y = 10   # global variable

def my_function():
    global y
    y = 4
    z = 5  # local variable
    print(z)

my_function()
print(y)
print(z)