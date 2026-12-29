import random
def rohanMultiplication(number):
    wrong = random.randint(1, 10)
    table = [i * number for i in range(1, 11)]
    table[wrong - 1] = random.randint(1, 10) * number
    return table

def iscorrect(table, number):
    for i in range(1, 11):
        if table[i - 1] != i * number:
            return False
    return True

if __name__ == "__main__":
    # print(rohanMultiplication(5))
    number = int(input("Enter a number: "))
    myTable = rohanMultiplication(number)
    print(myTable)
    wrongIndex = iscorrect(myTable, number)
    print("The table is wrong at index {wrongindex}")