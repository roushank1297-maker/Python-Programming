import os
print(dir(os))
print(os.getcwd())
os.chdir("C://")
print(os.getcwd())
f = open("roshu.txt")
print(os.listdir("C://"))
os.mkdir("This")     # create folder
os.makedirs("This/That") 
print(os.environ.get('path'))
print(os.path.join("C://", "roshu.txt"))
print(os.path.exists("C://roshu"))
print(os.path.isdir("C://program files"))