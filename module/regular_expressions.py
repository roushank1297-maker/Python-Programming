import re
mystr = """ Roshu bhai"""
patt = re.compile(r'fass')
patt = re.compile(r'.adm')
patt = re.compile(r'ai{2}')
patt = re.compile(r'(ai){1}')

# Special sequence
patt = re.compile(r'Fax\b')
patt = re.compile(r'27\b')
print(r"\n") 
matches = patt.finditer(mystr)
for match in matches:
    print(match)
    print(mystr[448:452])
    