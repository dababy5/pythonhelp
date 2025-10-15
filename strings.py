name = 'strings'

print(len(name))
print(name.find("s"))
print(name.rfind("s"))
print(name.capitalize())
print(name.upper())
print(name.lower())

name = ('bro123')
print(name.isdigit()) # only returns true if it is all numbers
print(name.isalpha()) # only returns true if it is all alphabetical character and spaces aren't alphabetical characters

phone_number = '1-234-543-1234'
print(phone_number.count('-'))
phone_number = phone_number.replace('-', '')
print(phone_number)
print(help(str))