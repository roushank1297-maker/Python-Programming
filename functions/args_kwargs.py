def function_name_print(a, b, c, d, e):
    print(a, b, c, d, e)
def funargs(normal, *args):
    print(type(args))
    print(args[0])
# function_name_print("Harry", "Rohan", "Skillf", "Hammad", "Shivam")

har = ["Harry", "Rohan", "Skillf", "Hammad", "Shivam"]
funargs(*har)