i = 0
while(i < 50):
    if i < 5:
        i += 1
        continue
    print(i, end=" ")
    if(i == 25):
        break
    i += 1

#second problem
i = 0
while(True):
    inp = int(input("Enter a number"))
    if inp > 100:
        print("Congrats you have entered a number greater than 100")
        break
    else:
        print("Try again")
        continue