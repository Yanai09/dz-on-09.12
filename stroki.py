n = int(input())
for i in range(n):
    stroka = input()
    if stroka[:4] == "####":
        continue
    elif stroka[:2] == "%%":
        print(stroka[2:]) 
    else:
        print(stroka)     