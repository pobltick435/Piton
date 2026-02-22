dice1 = []
dice2 = []
dicetotal = []
d1 = 1
d2 = 1

while True:
    choice = int(input("""1-change dice 1 value,
2-change dice 2 value,
3-calculate,
4-stop,
-"""))

    if choice == 1:
        d1 = int(input("max value: "))
        dice1 = []                      # Очистка
        for n in range(1, d1+1):
            dice1.append(n)

    if choice == 2:
        d2 = int(input("max value: "))
        dice2 = []                      # Очистка
        for i in range(1, d2+1):
            dice2.append(i)

    if choice == 3:
        dicetotal = []                  # Очистка
        for number1 in dice1:
            for number2 in dice2:
                dicetotal.append(number1 + number2)

        for numbers in range(2, d1+d2+1):
            result = round((dicetotal.count(numbers) / len(dicetotal)) * 100, 3)
            print(numbers, "-", result, "%")

    if choice == 4:
        break