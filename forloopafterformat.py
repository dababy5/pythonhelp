for x in range(1,21):
    if x==13:
        continue # skips over 13
    else:
        print(x)

#nested loops is below this
for y in range(3):
    for x in range(1,10):
        print(x, end="")
    print()