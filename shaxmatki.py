razmer = int(input())
while razmer > 9 or razmer < 1:
    print("Размер должен быть от 1 до 9. Введите снова:")
    razmer = int(input())
bukvy = "ABCDEFGHI"
for i in range(razmer, 0, -1):
    for j in range(razmer):
        print(bukvy[j] + str(i), end=' ')
    print()