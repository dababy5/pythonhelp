foods =[]
prices = []
total = 0

while True:
    food = input("What food do you want to buy? ")
    if food.lower() == "q":
        break
    else:
        price = float(input(f"What price of {food}"))
        foods.append(food)
        prices.append(price)

print("----cart----")

for food in foods:
    print(food, end='')


