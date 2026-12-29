import time
initial = time.time()
print(initial)
k = 0
while(k < 5):
    print("This is roshu bhai")
    k += 1
print("while loop ran in", time.time() - initial, "Seconds")
initial2 = time.time() 
for i in range(5):
    print("This is roshu bhai")
print("for loop ran in", time.time() - initial2, "Seconds")

localtime = time.asctime(time.localtime(time.time()))
print(localtime)