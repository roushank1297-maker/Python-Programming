# String are immutable
a = "roshu"
print(len(a))
print(a.upper())  # Capital letter
print(a.lower())  # Small letter
print(a.rstrip("!"))
print(a.replace("roshu", "kumar"))  # Replace 
print(a.split(" "))
blogHeading = "introduction to rk"
print(blogHeading.capitalize())

str = "Welcome to the Console!!!"
print(str)
print(len(str))
print(len(str.center(50)))
print(str.endswith("!!!"))
print(str.endswith("to", 4, 10))
print(str.find("to"))  # find word
print(str.find("tothe"))   # not available in sentence give -1
print(str.isalphaalpha())

