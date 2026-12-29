import time
t = time.strftime("%H:%M:%S")
print("Current time is:", t)

hour = int(time.strftime("%H"))
print("Current hour is:", hour)

if (hour > 0 and hour < 12):
    print("Good Morning")
elif (hour >= 12 and hour < 16):
    print("Good Afternoon")
else:
    print("Good Evening")
