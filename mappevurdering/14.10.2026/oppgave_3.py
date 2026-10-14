rader = int(input("Hvor mange rader vil du ha? "))

for i in range(1, rader + 1):
    for n in range(1, i + 1):
        print(n, end=" ")
    print()
