sinf = [
    {"ism": "Ali", "baho": 5},
    {"ism": "Vali", "baho": 3},
    {"ism": "Gulnoza", "baho": 4},
]
for o in sinf:
    if o["baho"] >= 4:
        print(o["ism"])
print(len(sinf), sinf[1]["ism"])