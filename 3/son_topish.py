import random

son = random.randint(1, 100)   # kompyuter tasodifiy son o‘ylaydi
urinish = 0

while True:
    taxmin = int(input("Taxminingiz: "))
    urinish = urinish + 1
    if taxmin == son:
        print(f"Topdingiz! {urinish} ta urinishda.")
        break
    elif taxmin < son:
        print("Kattaroq son ayting")
    else:
        print("Kichikroq son ayting")