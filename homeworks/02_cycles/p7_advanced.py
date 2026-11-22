"""
Задача 1 (advanced). Анализ температурных рядов.

Дан список температур temps.

1.1. Верните список температур без выбросов:
     только значения в диапазоне [-50, 50] включительно.
1.2. Верните список "нормализованных" значений:
     каждое значение минус среднее по исходному списку.
1.3. Верните список индексов, где температура отрицательная.
1.4. Верните dict: {индекс: температура} только для
     отрицательных температур.
1.5. Верните список температур, отсортированных по abs.
"""


def filter_outliers(temps):
    # Используется генератор списка и условие с двойным неравенством
    return [x for x in temps if -50 <= x <= 50]


def normalized(temps):
    # Считается средняя температура
    # Методы sum() для суммы элементов, len() для длины списка
    av = sum(temps) / len(temps)
    # Используется генератор списка
    return [x - av for x in temps]


def negative_indices(temps):
    # Используется генератор списка и условие
    # Используется метод index(), чтобы получить индекс нужного элемента
    return [temps.index(x) for x in temps if x < 0]


def negative_dict(temps):
    # Используется генератор списков, а также предыдущая функция
    # В список заносится кортеж (индекс, значение из списка temps по этому индексу)
    # Список кортежей превращается в словарь
    return dict([(i, temps[i]) for i in negative_indices(temps)])


def sorted_by_abs(temps):
    # Для сортировки используется метод sorted()
    # Ключ для сортировки - лямбда-функция
    # abs() вычисляет модуль числа
    return sorted(temps, key=lambda x: abs(x))


if __name__ == "__main__":
    temps = [3, -5, 120, -15, 7, -60, 4, 0]
    assert filter_outliers(temps) == [3, -5, -15, 7, 4, 0]
    avg = sum(temps) / len(temps)
    assert normalized(temps) == [t - avg for t in temps]
    assert negative_indices(temps) == [1, 3, 5]
    assert negative_dict(temps) == {1: -5, 3: -15, 5: -60}
    assert sorted_by_abs(temps) == [0, 3, 4, -5, 7, -15, -60, 120]
    print("task1 (advanced): все тесты пройдены.")

"""
Задача 2 (advanced). Снапшоты состояния счётчика.

Счётчик меняется по шагам. Дан список изменений deltas.
Начальное значение — start.

2.1. Верните список снапшотов состояния после каждого шага
     (включая начальное значение).
2.2. Верните список только положительных снапшотов.
2.3. Верните список пар (шаг, значение) для снапшотов,
     где значение изменилось относительно предыдущего.
2.4. Верните множество уникальных значений снапшотов.
2.5. Верните кортеж (max, min) значений снапшотов.
"""


def snapshots(start, deltas):
    # В список уже заносится стартовое число по условию
    result = [start]
    for x in deltas:
        # Переменная обновляется на величину дельты
        start += x
        # Сразу же новое значение добавляется в список
        result.append(start)
    return result


def positive_snapshots(start, deltas):
    # Используется генератор списков и предыдущая функция
    return [x for x in snapshots(start, deltas) if x > 0]


def changes(start, deltas):
    # Создается пустой список для результата
    result = []
    # Цикл идет по индексу и элементу
    for i, x in enumerate(deltas):
        # Если дельта на шаге не равна нулю,
        if x != 0:
            # то в список добавляется кортеж (индекс + 1, снапшот по этому индексу)
            # +1, т.к. в список попадают номера шагов, а не индексы
            # используется функция snapshots(start, deltas) для получения снапшотов
            result.append((i+1, snapshots(start, deltas)[i+1]))
    return result


def unique_values(start, deltas):
    # используется функция snapshots(start, deltas) для получения снапшотов
    # список от функции превращается в множество - таким образом, остаются только уникальные элементы
    return set(snapshots(start, deltas))


def min_max(start, deltas):
    # Возвращается кортеж
    # используется функция snapshots(start, deltas) для получения снапшотов
    # используется функции max(), min() для получения значений из списков
    return (max(snapshots(start, deltas)), min(snapshots(start, deltas)))


if __name__ == "__main__":
    assert snapshots(0, [1, 2, -1, 3]) == [0, 1, 3, 2, 5]
    assert positive_snapshots(0, [1, 2, -1, 3]) == [1, 3, 2, 5]
    assert changes(0, [1, 2, -1, 3]) == [(1, 1), (2, 3), (3, 2), (4, 5)]
    assert unique_values(0, [1, 2, -1, 3]) == {0, 1, 2, 3, 5}
    assert min_max(0, [1, 2, -1, 3]) == (5, 0)
    print("task2 (advanced): все тесты пройдены.")


"""
Задача 3 (advanced). Обработка логов с уровнями.

Лог — список строк "LEVEL:message".

3.1. Верните dict: {уровень: количество записей}.
3.2. Верните список сообщений уровня "ERROR".
3.3. Верните список уровней, отсортированных по
     убыванию частоты (key=lambda).
3.4. Верните True, если есть и "ERROR", и "WARN".
3.5. Верните список сообщений длиной > 4 в верхнем регистре.
"""


def level_counts(logs):
    # Сначала создаётся список всех уровней (с повторениями)
    # Используется генератор списков, элемент списка делится с помощью split()
    # Затем из полученного списка после разбивки по индексу извлекается первый элемент
    levels = [x.split(":")[0] for x in logs]
    # Используется генератор списков и метод count() для подсчета вхождений уровней в список
    # Создается кортеж (уровень, вхождения), список кортежей преобразовывается в словарь
    return dict([(x, levels.count(x)) for x in levels])


def error_messages(logs):
    # Используется генератор списков, элементы из исходного извлекаются с помощью split() и индексов
    return [x.split(":")[1] for x in logs if x.split(":")[0] == "ERROR"]


def levels_by_frequency(logs):
    # Создается отсортированный список кортежей (элемент, частота)
    # Используется предыдущая функция level_counts(), чтобы получить словарь с частотами
    # Используется лямбда-функция, чтобы указать сортировку по элементам
    lev_freq = sorted(level_counts(logs).items(), key=lambda item: item[1], reverse=True)
    # Используется генератор списков, из кортежей извлекается нулевой по индексу элемент - уровень
    return [x[0] for x in lev_freq]


def has_error_and_warn(logs):
    # Используется поиск подстроки и логический оператор "и"
    # Используется функция level_by_frequency для получения списка уровней
    return 'ERROR' in levels_by_frequency(logs) and 'WARN' in levels_by_frequency(logs)


def long_messages_upper(logs):
    # Используется генератор списков с условием
    # Метод split() разбивает строку по разделителю
    # Метод upper() приводит к верхнему регистру
    return [x.split(":")[1].upper() for x in logs if len(x.split(":")[1]) > 4]


if __name__ == "__main__":
    logs = ["INFO:start", "WARN:slow", "ERROR:fail", "INFO:done", "ERROR:crash"]
    assert level_counts(logs) == {"INFO": 2, "WARN": 1, "ERROR": 2}
    assert error_messages(logs) == ["fail", "crash"]
    assert levels_by_frequency(logs) == ["INFO", "ERROR", "WARN"]
    assert has_error_and_warn(logs) is True
    assert long_messages_upper(logs) == ["START", "CRASH"]
    print("task3 (advanced): все тесты пройдены.")

"""
Задача 4 (advanced). Корзина с категориями.

Корзина — список кортежей (название, цена, количество).

4.1. Верните список названий товаров.
4.2. Верните общую стоимость корзины (цена * количество).
4.3. Верните список товаров дороже 100 (по цене за штуку).
4.4. Верните список кортежей (название, стоимость позиции),
     отсортированных по стоимости по убыванию.
4.5. Верните dict: {название: стоимость позиции}.
"""


def names(cart):
    # Используется генератор списков
    # В список записывается только первый элемент каждого кортежа из исходного списка
    return [x[0] for x in cart]


def total(cart):
    # Используется генератор списков
    # Используется метод sum() для получения суммы всех элементов нового списка
    return sum(x[1] * x[2] for x in cart)


def expensive(cart):
    # Используется генератор списков с условием
    return [x for x in cart if x[1] > 100]


def sorted_by_position_cost(cart):
    # Создается список кортежей (название, стоимость позиции)
    # Используется генератор списков
    cart_cost = [(x[0], x[1] * x[2]) for x in cart]
    # Возвращается отсортированный по второму элементу кортежа список
    # Методы: sorted(reverse=True) для сортировки, лямбда-функция для сортировки по второму элементу
    return sorted(cart_cost, key=lambda x: x[1], reverse=True)

def position_costs(cart):
    # Используется предыдущая функция для получения кортежей (название, стоимость позиции)
    # Список кортежей превращается в словарь
    return dict(sorted_by_position_cost(cart))


if __name__ == "__main__":
    cart = [("apple", 50, 2), ("laptop", 1000, 1), ("pen", 10, 5)]
    assert names(cart) == ["apple", "laptop", "pen"]
    assert total(cart) == 50 * 2 + 1000 * 1 + 10 * 5
    assert expensive(cart) == [("laptop", 1000, 1)]
    assert sorted_by_position_cost(cart) == [
        ("laptop", 1000),
        ("apple", 100),
        ("pen", 50),
    ]
    assert position_costs(cart) == {
        "apple": 100,
        "laptop": 1000,
        "pen": 50,
    }
    print("task4 (advanced): все тесты пройдены.")


"""
Задача 5 (advanced). Таблица оценок: аналитика по студентам.

Таблица — список списков: строки — студенты, столбцы — оценки.
Имена студентов — отдельный список names той же длины.

5.1. Верните плоский список всех оценок.
5.2. Верните список средних оценок по студентам.
5.3. Верните список имён студентов со средним >= 4.5.
5.4. Верните dict: {имя: средняя оценка}.
5.5. Верните список имён студентов, отсортированных
     по средней оценке по убыванию.
"""


def flat(grades):
    # Используется генератор списков с вложенным циклом
    return [x for student in grades for x in student]


def averages(grades):
    # Используется генератор списков
    # Используются методы sum() для суммы, len() для длины списка
    return [sum(student)/len(student) for student in grades]


def top_students(names, grades):
    # Используется генератор списка (цикл идет по элементу и индексу)
    # Используется условие с обращением по индексу к результату функции averages()
    return [name for i, name in enumerate(names) if averages(grades)[i] > 4.5]

def name_to_average(names, grades):
    # Используется функция averages для списка средних
    # Используется функция zip(), которая соединяет два списка (имена и оценки)
    # Список кортежей (имя, средняя оценка) превращается в словарь
    return dict(zip(names, averages(grades)))


def sorted_names(names, grades):
    # Создаётся список имён (ключей) из словаря (используется функция name_to_average())
    # Список сортируется (sorted()) по значению ключа (лямбда-функция)
    # На выходе в n_av_sorted список кортежей (имя, средняя оценка)
    n_av_sorted = sorted(name_to_average(names, grades).items(), key=lambda x: x[1], reverse=True)
    # Используется генератор списков и обращение по индексу только к первому элементу каждого кортежа
    return [x[0] for x in n_av_sorted]


if __name__ == "__main__":
    names = ["Ann", "Bob", "Cara"]
    grades = [[5, 5, 4], [3, 3, 4], [5, 5, 5]]
    assert flat(grades) == [5, 5, 4, 3, 3, 4, 5, 5, 5]
    assert averages(grades) == [14 / 3, 10 / 3, 5.0]
    assert top_students(names, grades) == ["Ann", "Cara"] # Добавила Ann, она тоже подходит
    assert name_to_average(names, grades) == {
        "Ann": 14 / 3,
        "Bob": 10 / 3,
        "Cara": 5.0,
    }
    assert sorted_names(names, grades) == ["Cara", "Ann", "Bob"]
    print("task5 (advanced): все тесты пройдены.")