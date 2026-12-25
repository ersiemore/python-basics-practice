"""Задача № 009 из 40. Дневник расходов.

Тема — цикл for, range, накопление суммы, счётчик.
Сложность — 2 из 6.

Часть 1. Программа

Человек несколько дней записывал расходы и задал себе дневной лимит.
Превышение — это когда расход строго больше лимита.

Входные данные
    Первая строка — дневной лимит, целое число от 0.
    Вторая строка — количество дней n, целое число от 0.
    Следующие n строк — расходы по дням, целые числа от 0.

Выходные данные
    На первой строке — сумма всех расходов.
    На второй — количество дней с превышением.
    На третьей — номер первого дня с превышением, дни считаются с 1.
    Если превышений не было, на третьей строке выведи 0.

Пример
    Ввод
        500
        4
        300
        700
        500
        900
    Вывод
        2400
        2
        2

Граничные случаи
    Лимит   Расходы    Сумма   Превышений   Первый день
      500   нет            0            0             0
      500   500, 500    1000            0             0
        0   0, 10         10            1             2
      100   200          200            1             1

Требования
    Расчёт вынеси в функцию. Она принимает лимит и список расходов.
    Используй цикл for. Функции sum и max не применяй.
    Ввод и вывод оставь в блоке if __name__ == "__main__".

Часть 2. Чтение кода

Не запуская код, напиши в комментарии, что выведет программа, и объясни почему.

    total = 0
    for number in range(2, 10, 3):
        if number == 5:
            continue
        total += number
    print(number, total)
"""






# Часть 1
def summ_expenses(expense: list[int]) -> int:
    total = 0

    for all_of_expense in expense:
        total += all_of_expense

    return total

def count_days_over_limit(limit: int, expense: list[int]) -> int:
    count = 0


    for counter_day_limits in expense:
        if counter_day_limits > limit:
            count += 1


    return  count

def number_first_day(limit: int, expense: list[int]) -> int:
    number_day = 0

    for days in expense:
        number_day += 1
        if days > limit:
            return number_day

    return 0





if __name__ == "__main__":
    limits = int(input())
    days_limit = int(input())
    expensing = []
    for i in range(1, days_limit + 1):
        expense = int(input())
        expensing.append(expense)

    print(summ_expenses(expensing))
    print(count_days_over_limit(limits, expensing))
    print(number_first_day(limits, expensing))






# Часть 2
# Ответ 10
# Почему но continue пропустит число 5 и не прибавит к тотал

