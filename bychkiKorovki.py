stroka1 = input()
stroka2 = input()
byki = 0
korovy = 0
for i in range(len(stroka1)):
    if stroka1[i] == stroka2[i]:
        byki += 1
    elif stroka1[i] in stroka2:
        korovy += 1
print(byki, korovy)