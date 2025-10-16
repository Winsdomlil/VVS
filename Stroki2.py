def lvl1():
    text_1 = input("Введите текст\n")
    func = int(input('Выбери функцию.\n1.upper\n2.lower\n3.capitalize\n'))
    if func == 1:
        return text_1.upper()
    elif func == 2:
        return text_1.lower()
    else:
        return text_1.capitalize()


def lvl2():
    text_2 = input("Введите текст\n")
    func = int(input('Выбери функцию.\n1.find\n2.rfind\n3.replace\n4.count\n5.index\n'))
    if func == 1:
        return text_2.find(input())
    elif func == 2:
        return text_2.rfind(input())
    elif func == 3:
        menyaem = input().split()
        return text_2.replace(menyaem[0], menyaem[1])
    elif func == 4:
        return text_2.count(input())
    elif func == 5:
        stroka = input()
        if stroka in text_2:
            return text_2.index(stroka)
        else:
            return 'Такого в тексте нет'


def lvl3():
    text_3 = input("Введите текст\n")
    func = int(input('Выбери функцию.\n1.split\n2.join\n'))
    razd = input("Впиши разделитель\n")
    if func == 1:
        return text_3.split(razd)
    if func == 2:
        s = ''.join(text_3.split(razd))
        return s


def lvl4():
    text_4 = input("Введите текст\n")
    func = int(input('Выбери функцию.\n1.isdigit\n2.isalpha\n3.strip\n4.lstrip\n5.rstrip\n'))
    if func == 1:
        return text_4.isdigit()
    elif func == 2:
        return text_4.isalpha()
    elif func == 3:
        return text_4.strip()
    elif func == 4:
        return text_4.lstrip()
    elif func == 5:
        return text_4.rstrip()


def lvl5():
    stroka = '__PyTHOn;is;AweSOMe;____'
    return stroka.replace('_', '').replace(';', ' ').lower().capitalize()


print(lvl5())
