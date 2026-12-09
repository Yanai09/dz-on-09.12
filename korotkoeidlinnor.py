slova = []
while True:
    slovo = input()
    if slovo == "стоп":
        break
    slova.append(slovo)
korotkoe = slova[0]
dlinnoye = slova[0]
for slovo in slova:
    if len(slovo) < len(korotkoe):
        korotkoe = slovo
    if len(slovo) > len(dlinnoye):
        dlinnoye = slovo
vse_est = True
for bukva in korotkoe:
    if bukva not in dlinnoye:
        vse_est = False
        break
if vse_est:
    print("ДА")
else:
    print("НЕТ")
