stroka = input()
oshibka = False
for simvol in stroka:
    if not (('a' <= simvol <= 'z') or ('0' <= simvol <= '9') or simvol == '_'):
        print("Неверный символ:", simvol)
        oshibka = True
        break
if not oshibka:
    print("OK")