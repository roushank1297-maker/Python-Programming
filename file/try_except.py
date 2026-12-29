print("Enter num1: ")
num1 = int(input())
print("Enter num2: ")
num2 = int(input())
try:
    print("Sum of num1 + num2: ", int(num1) + int(num2))
except Exception as e:
    print(e)


#second problem
f1 = open("roshu.txt")
try:
    f = open("does.txt")

except EOFError as e:
    print("print eof error aa gaya hai", e)

except IOError as e:
    print("Print IO error aa gaya hai", e)
    
except Exception as e:
    print(e)

else:
    print("This will run only if except is not running")

finally:
    print("Run this anyway....")
    f1.close()
    
print("Important stuff")