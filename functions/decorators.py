# def function():
#     print("Following now")

# func2 = function
# del function
# func2()


# def funcret(num):
#     if num == 0:
#         return print
#     if num == 1:
#         return int
# a = funcret(1)
# print(a)


# def executor(func):
#     func("This")

# executor(print)


def dec(func1):
    def nowexec():
        print("Executing now")
        func1()
        print("Executed")
    return nowexec

def who_is_roshu():
    print("roshu is a good boy")

who_is_roshu = dec(who_is_roshu)
who_is_roshu()