import json

data = '{"var1":"roshu", "var2":55}'
print(data)

parsed = json.loads(data)
print(parsed['var1'])
print(type(parsed))

# data2 {
#     "channel_name" : "xmart_roshan",
#     "cars" : ['bmw', 'audi a8', 'ferrari']
#     # "fridge" : ('roti', 540),
#     "isbad" : False
# }

# jscomp = json.dumps(data2)
# print(jscomp)

# def speak(str):
#     from win32com.client import Dispatch
#     speak = Dispatch("SAPI.spvoice")
#     speak.speak(str)

# if __name__ == '__main__':
#     speak("You are the best my friend")