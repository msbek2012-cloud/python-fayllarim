ismlar = ["Abdulloh","Nurbek","Muahmmadaziz","Muhammadosidq"]
print(ismlar[-2])
print(len(ismlar))
ismlar.append("Ibrohimjon")
ismlar.remove("Abdulloh")
print(len(ismlar))
#print(ismlar[0])
#print(ismlar[1])

ismlar.sort()

for ism in ismlar:
    print(ism)


