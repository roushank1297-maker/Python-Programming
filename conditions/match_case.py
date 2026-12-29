x = int(input("Enter the value of x: "))
match x:
    case 0:
        print("x is zero")
    case 1:
        print("case is 1")

    # Empty case with if condition
    case _ if x < 10:
        print(x, "is < 10")
    case _ if x != 90:
        print(x, "is not 90")

    # so it is basically just an else:
    case _:
        print(x)