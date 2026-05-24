#heart
rows = 18

for i in range(6):
    print(" " * (7 - i) + "*" * (10 + i * 2) + " " * (14 - i * 2) + "*" * (10 + i * 2))

for i in range(rows):
    print(" " * (i + 1) + "*" * (46 - i * 2))


#pyramid

for i in range(rows):
    for j in range(rows - i - 1):
        print(" ", end="")
    for k in range(i + 1):
        print("* ", end="")
    print()


size = 12

for i in range(size):
    if i == 0 or i == size - 1:
        print("* " * size)
    else:
        print("* " + "  " * (size - 2) + "*")


        

