maks_dlina = int(input())
n = int(input())
for i in range(n):
    zagolovok = input()
    if len(zagolovok) > maks_dlina:
        print(zagolovok[:maks_dlina - 3] + "...")
    else:
        print(zagolovok)