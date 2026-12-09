n = int(input())
for i in range(1, n + 1):
    stroka = input()
    nomer = stroka.find("кот")
    if nomer != -1:
        print(i, nomer + 1)