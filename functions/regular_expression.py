import re

pattern = "I"
text = """ I am Roushan Kumar from Bihar. I am 2nd year B.tech student in IIIT BHUABNESWAR. I want to  become Embedded Engineer. """

match = re.search(pattern,text)
print(match)

# matches = re.finditer(pattern, text)
# for match in matches:
#     print(match.span())
#     print(match.span()[0])
#     print(text[match.span()[0], match.span()[1]])