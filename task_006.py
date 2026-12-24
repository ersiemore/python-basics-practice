"""Задача № 006 из 100. Автобусы для экскурсии.

Тема — целые числа и граничные случаи.
Сложность — 1 из 6.

Турфирма везёт группу на экскурсию. Автобусы одинаковой вместимости.
Каждому пассажиру нужно отдельное место. Все едут одновременно.
Если пассажиров нет, автобусы не заказывают.

Входные данные
    Первая строка — число пассажиров, целое число от 0.
    Вторая строка — число мест в одном автобусе, целое число от 1.

Выходные данные
    На первой строке выведи минимальное число автобусов.
    На второй — общее число свободных мест в заказанных автобусах.
    Выводи только два целых числа, каждое с новой строки.

Пример
    Ввод
        23
        10
    Вывод
        3
        7

Граничные случаи
    Пассажиры   Мест в автобусе   Автобусы   Свободные места
            0                10          0                 0
            1                10          1                 9
           20                10          2                 0
           21                10          3                 9
            7                 1          7                 0
"""



def excursion_bus(passengers: int, size_bus: int) -> tuple[int, int]:
    if passengers < 0 or size_bus < 1:
        raise ValueError("Ошибка диапазона")


    minimal_bus = passengers // size_bus
    remaining_passengers = passengers % size_bus
    if remaining_passengers > 0:
        minimal_bus += 1

    free_seats = minimal_bus * size_bus - passengers

    return minimal_bus, free_seats

if __name__ == "__main__":

    count_passengers = int(input())
    fill_bus = int(input())

    minimal_bus, free_seats = excursion_bus(count_passengers, fill_bus)

    print(minimal_bus)
    print(free_seats)