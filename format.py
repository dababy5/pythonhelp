price = 3777.13159

print(f"Price: {price:.2f}") #decimal place and float
print(f"Price: {price:10}")
print(f"Price: {price:010}")
print(f"Price: {price:<10}") # you can use ^ or > default or use + to show positive or negative or just a space
print(f"Price: {price:+,.2f}") # comma is thousands flag and shows how you can combine

food = input("What food do you like?")

while not food == "quit":
    print(f'you like {food}')
    food = input("What food do you like?")
print('bye')

# you can use break for while loops if you wanna use while true

for x in reversed(range(1,11)): # if you wanna count by 2 you do (1,11,2)
    print(x)

print('Happy New Year')

credit_card = "1234-5678-9101-1112"

for digit in credit_card:
    print(digit)