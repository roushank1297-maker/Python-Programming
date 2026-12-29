yearAge = int(input("What is your Age/Year of birth"))
if yearAge < 125:
    isAge = True
    isyear = False

elif yearAge > 1900:
    isyear = True

elif yearAge < 1900:
    print("There was some problem with your age/year of birth")
    exit()

elif yearAge > 2019:
    print("you are not yet born")
    exit()
    
else:
    print("There was some problem with your age/year of birth")
    exit()

if yearAge < 1900 and len(str(isyear)):
    print("you seem to be the oldest person alive")
    exit()

if yearAge > 2019:
    print("you are not yet born")
    exit()

if isAge:
    yearAge = 2019 - yearAge

print(f"you will be 100 years old in {yearAge + 100}")

interestedyear = int(input("Enter the year you want to know your age in\n"))
print(f"you will be {interestedyear - yearAge} years old in {interestedyear}")