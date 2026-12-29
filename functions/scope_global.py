l = 10  # Global
def function(n):
    l = 5   # Local
    m = 8   # Local
    l = l + 45
    print(l,m)
    print(n, "I have printed")

function("This is me")
print(l)

# second problem
def roshu():
    x = 20
    def rohan():
        global x
        x = 88
    print("before calling rohan()", x)
    rohan()
    print("after calling rohan()", x)
    roshu()