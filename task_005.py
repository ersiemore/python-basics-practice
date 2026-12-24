"""Задача № 005 из 100. Сборка заказа.

Повторение — арифметика, условия и вывод нескольких значений.
Сложность — 1 из 6.

На складе собирают заказ. Если товара не хватает, заказ целиком
отклоняют. Если товара хватает, в коробки упаковывают только заказанные
товары. Каждую коробку заполняют до конца, последнюю можно отправить
неполной. Для пустого заказа коробки не нужны.

Входные данные
    Три целых числа, каждое с новой строки.
    1. Запас товара на складе (от 0).
    2. Количество заказанных товаров (от 0).
    3. Вместимость одной коробки (от 1).

Выходные данные
    Если заказ отклонён, выведи только «Недостаточно товара» без кавычек.
    Иначе выведи минимальное число коробок на первой строке и остаток
    товара на складе после отправки на второй строке.

Пример
    Ввод
        30
        23
        5
    Вывод
        5
        7

Граничные случаи
    Запас   Заказ   Вместимость   Коробки   Остаток
       10      10             5         2         0
       10       0             5         0        10
        4       3             5         1         1
        0       0             1         0         0
        9      10             5   Недостаточно товара
"""

def process_order(
    stock: int,
    order_quantity: int,
    box_capacity: int
) -> tuple[int, int] | None:
    if stock < 0 or order_quantity < 0 or box_capacity < 1:
        raise ValueError("Некорректные входные данные")

    if order_quantity > stock:
        return None

    boxes_needed, remaining_items = divmod(order_quantity, box_capacity)
    remaining_stock = stock - order_quantity

    if remaining_items > 0:
        boxes_needed += 1

    return boxes_needed, remaining_stock


if __name__ == "__main__":
    stock = int(input())
    order_quantity = int(input())
    box_capacity = int(input())

    result = process_order(stock, order_quantity, box_capacity)

    if result is None:
        print("Недостаточно товара")
    else:
        boxes_needed, remaining_stock = result
        print(boxes_needed)
        print(remaining_stock)