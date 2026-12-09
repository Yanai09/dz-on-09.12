n = int(input())
for i in range(n):
    sovet = input()
    if sovet[:3] == "не " or sovet[:3] == "Не ":
        print(sovet[3:])
    else:
        print(sovet)      