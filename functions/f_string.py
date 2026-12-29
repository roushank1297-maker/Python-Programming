me = 1
a1 = 3
# a = "this is %s" %(me, a1)
a = "this is {1} {0}"
b = a.format(me, a1)
print(b)

c = f"this is {me} {a1} {4*65}"
print(c)


# second example
letter = "Hey my name is {} and I am from {}"
country = "India"
name = "Roushan"

print(letter.format(name, country))
print(f"Hey my name is {name} and I am from {country}")

price = 49.99
print(f"The price is {price:.2f}")

print(type(f"{2 * 30}"))