"""
Задача 1 (base). Журнал температур.

Устройство пишет температуру каждый час. Дан список чисел temps.

1.1. Верните список только тех температур, которые выше 0.
1.2. Верните сумму всех температур.
1.3. Верните среднее арифметическое (как float).
1.4. Верните количество температур ниже -10.
1.5. Верните список температур, округлённых до целого
     (используйте int(x) для простоты).
"""


def above_zero(temps):
    # Используется генератор списков с условием
    return [x for x in temps if x > 0]


def total(temps):
    # Используется метод для суммы элементов списка sum()
    return sum(temps)


def average(temps):
    # Используются методы sum() для суммы элементов, len() для длины списка
    return sum(temps) / len(temps)


def below_minus_ten(temps):
    # Используются методы:
    # len() - длина списка
    # list() - метод для превращения в список
    # filter() - метод для фильтрации списка, возвращает итератор
    # lambda-функция для условия фильтрации
    return len(list(filter(lambda x: x < -10, temps)))


def rounded(temps):
    # Используется генератор списков и превращение в целое число (с округлением)
    return [int(x) for x in temps]


if __name__ == "__main__":
    temps = [3, -5, 0, 12, -15, 7, -20, 4]
    assert above_zero(temps) == [3, 12, 7, 4]
    assert total(temps) == -14
    assert average(temps) == -14 / 8
    assert below_minus_ten(temps) == 2
    assert rounded(temps) == [3, -5, 0, 12, -15, 7, -20, 4]
    print("task1 (base): все тесты пройдены.")


"""
Задача 2 (base). Снапшоты счётчика.

Счётчик каждую секунду увеличивается на 1, начиная с 0.
Нужно сохранить снапшоты его значений.

2.1. Верните список значений счётчика от 0 до n включительно.
2.2. Верните список значений от 0 до n, кратных 3.
2.3. Верните список значений от n до 0 в обратном порядке.
2.4. Верните список квадратов значений от 0 до n.
2.5. Верните сумму значений от 0 до n, кратных 5.
"""


def snapshots(n):
    # Используется генератор списка
    return [x for x in range(n+1)]


def multiples_of_three(n):
    # Используется функция snapshots(n), чтобы не генерировать список заново
    # Используется генератор списков, чтобы сгенерировать список по условию (кратно 3)
    return [x for x in snapshots(n) if x % 3 == 0]


def reversed_snapshots(n):
    # Используется функция snapshots() для создания списка
    result = snapshots(n)
    # Используется метод reverse(), который изменяет список
    result.reverse()
    return result


def squares(n):
    # Используется генератор списков
    # В новый список попадают квадраты значений
    return [x ** 2 for x in range(0, n+1)]


def sum_multiples_of_five(n):
    # Используется генератор списков с условием (кратно 5)
    # Используется метод sum() для суммы элементов списка
    return sum([x for x in range(0, n+1) if x % 5 == 0])


if __name__ == "__main__":
    assert snapshots(4) == [0, 1, 2, 3, 4]
    assert multiples_of_three(10) == [0, 3, 6, 9]
    assert reversed_snapshots(3) == [3, 2, 1, 0]
    assert squares(3) == [0, 1, 4, 9]
    assert sum_multiples_of_five(12) == 0 + 5 + 10
    print("task2 (base): все тесты пройдены.")

"""
Задача 3 (base). Обработка логов.

Лог — список строк вида "LEVEL:message", например "INFO:start".

3.1. Верните список только сообщений (без "LEVEL:").
3.2. Верните список только уровней (INFO, WARN, ERROR).
3.3. Верните количество записей уровня "ERROR".
3.4. Верните список сообщений, длина которых больше 5.
3.5. Верните True, если есть хотя бы одна запись "ERROR:...".
"""


def messages(logs):
    # Используется генератор списков
    # В список включается только второй элемент после деления элемента списка по разделителю
    # Метод split(":") для деления строки по разделителю
    return [x.split(":")[1] for x in logs]


def levels(logs):
    # Используется генератор списков
    # В список включается только первый элемент после деления элемента списка по разделителю
    # Метод split(":") для деления строки по разделителю
    return [x.split(":")[0] for x in logs]


def error_count(logs):
    # Используется метод count() для подсчета вхождений подстроки в строку
    return levels(logs).count("ERROR")


def long_messages(logs):
    # Используется генерация списков с проверкой по условию (длина больше или равна 5)
    # Используется метод len()
    return [x for x in messages(logs) if len(x) >= 5]


def has_error(logs):
    # Используется функция any(), чтобы найти соответствия в списке
    # Используется метод startswith(), чтобы проверить, начинается ли лог с ошибки
    return any(x.startswith("ERROR") for x in logs)


if __name__ == "__main__":
    logs = ["INFO:start", "WARN:slow", "ERROR:fail", "INFO:done", "ERROR:crash"]
    assert messages(logs) == ["start", "slow", "fail", "done", "crash"]
    assert levels(logs) == ["INFO", "WARN", "ERROR", "INFO", "ERROR"]
    assert error_count(logs) == 2
    assert long_messages(logs) == ["start", "crash"]
    assert has_error(logs) is True
    print("task3 (base): все тесты пройдены.")


"""
Задача 4 (base). Корзина покупок.

Корзина — список цен (числа).

4.1. Добавьте к корзине новую цену price (метод append).
4.2. Удалите первую цену из корзины (метод pop(0)).
4.3. Отсортируйте корзину по возрастанию (метод sort).
4.4. Верните копию корзины (метод copy).
4.5. Верните список цен со скидкой 10% (x * 0.9).
"""


def add_price(cart, price):
    # Используется метод append(), чтобы добавить в список значения
    # Изменяется изначальный список
    cart.append(price)
    return cart


def remove_first(cart):
    # Используется метод pop(), чтобы удалить из списка значение по индексу
    # Изменяется изначальный список
    cart.pop(0)
    return cart


def sorted_cart(cart):
    # Используется метод sort() для сортировки
    # При этом sort() работает с оригинальным списком, а не с копией
    cart.sort()
    return cart


def copy_cart(cart):
    # Используется метод copy() для создания копии списка
    # При этом метод работает с копией, поэтому записываем в новую переменную
    cart_copy = cart.copy()
    return cart_copy


def discounted(cart):
    # Используется генератор списков, где каждое значение из исходного умножается на 0.9
    return [x * 0.9 for x in cart]


if __name__ == "__main__":
    assert add_price([100, 200], 300) == [100, 200, 300]
    assert remove_first([100, 200, 300]) == [200, 300]
    assert sorted_cart([300, 100, 200]) == [100, 200, 300]
    assert copy_cart([100, 200]) == [100, 200]
    assert discounted([100, 200]) == [90.0, 180.0]
    print("task4 (base): все тесты пройдены.")

"""
Задача 5 (base). Таблица оценок.

Таблица — список списков: строки — студенты, столбцы — оценки.

5.1. Верните плоский список всех оценок (вложенный for).
5.2. Верните сумму всех оценок.
5.3. Верните максимальную оценку.
5.4. Верните количество оценок, равных 5.
5.5. Верните список средних оценок по каждому студенту.
"""


def flat(grades):
    # Создаётся пустой список для записи оценок
    result = []
    # Вложенный цикл идет сначала по каждому студенту, а затем по каждой его оценке
    for student in grades:
        for grade in student:
            # Используется метод append() для добавления элемента в список
            result.append(grade)
    return result


def total(grades):
    # Используется предыдущая функция flat(), метод sum() для суммы элементов
    return sum(flat(grades))


def maximum(grades):
    # Используется предыдущая функция flat(), метод max() для поиска максимума
    return max(flat(grades))


def count_fives(grades):
    # Используется предыдущая функция flat(), метод count() для поиска вхождений 5 в список
    return flat(grades).count(5)


def averages(grades):
    # Создаётся пустой список для записи оценок
    result = []
    for student in grades:
        # Используется метод append() для добавления элемента в список
        result.append(sum(student)/len(student))
    return result


if __name__ == "__main__":
    grades = [[5, 4, 5], [3, 3, 4], [5, 5, 5]]
    assert flat(grades) == [5, 4, 5, 3, 3, 4, 5, 5, 5]
    assert total(grades) == 39
    assert maximum(grades) == 5
    assert count_fives(grades) == 5
    assert averages(grades) == [14 / 3, 10 / 3, 5.0]
    print("task5 (base): все тесты пройдены.")