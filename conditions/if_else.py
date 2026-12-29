var1 = 6
var2 = 56
print("Enter var3: ")
var3 = int(input())

if var3 > var2:
    print("Greater")
elif var3 == var2:
    print("Equal") 
else:
    print("Lesser")

list= [5, 6, 7]
if 5 in list:
    print("Yes its in the list")


# Second problem
a = int(input("Enter your age: "))
print("Your age is", a)

if a > 18:
    print("you can drive")
    print("I am happy now")
else:
    print("You can not drive")
    print("I am not happy now")