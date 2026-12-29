countries = ("USA", "Canada", "Mexico", "Brazil", "Argentina")
temp = list(countries)
temp.append("Chile")
countries = tuple(temp)
temp.pop(3)
countries = tuple(temp)
print(countries)


tuple1 = (1, 2, 3, 4, 5, 3, 2, 1)
result = tuple1.count(3)
print(result)  
print(len(tuple1))  