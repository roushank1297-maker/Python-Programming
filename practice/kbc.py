questions = ["Which language was used to create fb?", "Python", "French", "Javascript", "Phd", "None", 4], ["Which language was used to create fb?", "Python", "French", "Javascript", "Php", "None", 4]

levels = [1000, 2000, 3000, 4000, 5000, 10000, 20000, 40000, 80000, 160000, 320000]

for i in range(0, len(questions)):
    questions = questions[i]
    print(f"Questions for Rs. {levels[i]}")
    print(f"a. {questions[1]}        b.{questions[2]}") 
    print(f"a. {questions[3]}        b.{questions[4]}")         
    reply = int(input("Enter your answer (1-4)"))
    if(reply == questions[-1]):
        print(f"correct answer, you have won Rs. {levels[i]}")
        if (i == 4):
            money = 10000
        elif (i == 9):
            money = 320000
        elif (i == 14):
            money = 10000000
        else:
            print("Wrong answer!")
            break

print(f"Your take home money is {money}")