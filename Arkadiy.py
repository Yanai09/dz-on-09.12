sms = input()
chislo_str = input()
bykva = input()
if len(bykva) != 1 or not chislo_str.isdigit():
    print("ОШИБКА")
else:
    chislo = int(chislo_str)
    if chislo < 1 or chislo > len(sms):
        print("ОШИБКА")
    else:
        if sms[chislo - 1] == bykva:
            print("ДА")
        else:
            print("НЕТ")