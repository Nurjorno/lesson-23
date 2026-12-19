
try:
    class summatovarov:
        def __init__(self,summa, vsegot):
            self.summa = summa
            self.vsegot = vsegot
        def info(self):
            if self.summa == ''   or self.vsegot == '':
                print("У вас всё пусто!")
            else:
                print(f"Сумма: {self.summa}")
                print(f"Всего трат: {self.vsegot}")
                print(f"Средняя трата: {self.summa / self.vsegot}")
    def startengine():
        global sum
        global vsego
        with open("summa.txt", "r") as file:
            content1 = file.read()
        with open("vsego_trat.txt", "r") as file:
            content2 = file.read()

        if content1 == "":
            content1 = 0
        else:
            content1 = int(content1)
            
        if content2 == "":
            content2 = 0
        else:
            content2 = int(content2)
        
        sum = content1
        vsego = content2
    startengine()
    while True:
        a = input("Введите расход (или 'стоп' или 'очистить'): ")
        if a.isalpha():
            if a.lower() == "стоп":
                total = summatovarov(sum,vsego)
                total.info()
            elif a.lower() == "очистить":
                with open("summa.txt", "w") as file:
                    pass
                with open("vsego_trat.txt", "w") as file:
                    pass
                
                startengine()
                print("Все данные очищены!")
            else:
                print("Ошибка! Нужно вводить число или 'стоп'")
        elif a.isdigit():
            if a == "0":
                print("Ошибка! трата на ноль невозможен!")
            else:
                sum += int(a)
                vsego += 1
                with open("summa.txt", "w") as file:
                    file.write(str(sum))
                with open("vsego_trat.txt", "w") as file:
                    file.write(str(vsego))
        elif a == "":
            print("Вы ввели не одной траты!")
        else:
            print("Ошибка!")
except ZeroDivisionError:
        print(f"Средняя трата: 0")