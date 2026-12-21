# task1.py — Домашняя работа 9, базовый уровень.
# Задача 1. Учёт товаров на складе (словари).


# ============================================================
# Задача 1. Учёт товаров на складе
# ============================================================
# Склад хранится в словаре stock вида {товар: количество},
# а цены — в словаре prices вида {товар: цена}.
#
# Подзадачи:
#   1.1. Вернуть остаток товара name на складе (или 0, если товара нет).
#   1.2. Обновить копию склада: прибавить delta к товару name
#        (если товара не было — создать запись).
#   1.3. Вернуть отсортированный список товаров, у которых остаток равен 0.
#   1.4. Посчитать общую стоимость всех товаров на складе по словарю prices
#        (если цены товара нет в prices, считать её равной 0).
#   1.5. Проверить, хватит ли остатков на складе для выполнения заказа
#        order вида {товар: нужное_количество}.


def hw_1_1_get_qty(stock: dict[str, int], name: str) -> int:
    """Вернуть количество товара name или 0, если его нет."""
    # Используется безопасный доступ по ключу: если ключа в словаре нет, возвращается 0
    return stock.get(name, 0)


def hw_1_2_add_stock(stock: dict[str, int], name: str, delta: int) -> dict[str, int]:
    """Вернуть копию словаря stock с увеличенным на delta остатком name."""
    # Создается копия словаря
    stock_copy = stock.copy()
    # Значение по заданному ключу обновляется на дельту или создается
    # Используется безопасный доступ
    stock_copy[name] = stock_copy.get(name, 0) + delta
    # Возвращается копия словаря
    return stock_copy


def hw_1_3_out_of_stock(stock: dict[str, int]) -> list[str]:
    """Вернуть отсортированный список товаров с нулевым остатком."""
    # Используется генератор списков с условием (количество равно нулю)
    # Список сортируется
    return sorted([k for k, v in stock.items() if v == 0])


def hw_1_4_total_value(stock: dict[str, int], prices: dict[str, float]) -> float:
    """Вернуть суммарную стоимость товаров на складе."""
    # Используется генератор списков: цикл идет по ключам в списке склада
    # Для подсчета суммы идет обращение по одному и тому же ключу к словарю склада и словарю заказа
    # Полученные значения перемножаются
    return sum([prices.get(name, 0) * stock[name] for name in stock.keys()])


def hw_1_5_can_fulfill(stock: dict[str, int], order: dict[str, int]) -> bool:
    """Вернуть True, если каждого товара из order хватает в stock."""
    # Цикл идет по ключу и значению в словаре заказа
    for key, value in order.items():
        # Для каждого ключа и значения из словаря заказа выполняется проверка:
        # такого ключа в словаре склада нет и/или значение по ключу меньше значения из словаря заказа
        if not stock.get(key) or stock[key] < value:
            # Если какое-то из условий не соблюдается, то возвращается False
            # Цикл прекращается, функция завершается
            return False
    # Если код выше проходится полностью, то возвращается True
    return True



# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    sample_stock = {"pen": 10, "book": 0, "bag": 3, "ruler": 0}
    sample_prices = {"pen": 50.0, "book": 400.0, "bag": 1200.0}

    assert hw_1_1_get_qty(sample_stock, "pen") == 10
    assert hw_1_1_get_qty(sample_stock, "laptop") == 0

    updated = hw_1_2_add_stock(sample_stock, "pen", 5)
    assert updated["pen"] == 15
    assert sample_stock["pen"] == 10
    assert hw_1_2_add_stock(sample_stock, "pencil", 4)["pencil"] == 4

    assert hw_1_3_out_of_stock(sample_stock) == ["book", "ruler"]
    assert hw_1_4_total_value(sample_stock, sample_prices) == 4100.0

    assert hw_1_5_can_fulfill(sample_stock, {"pen": 5, "bag": 3}) is True
    assert hw_1_5_can_fulfill(sample_stock, {"pen": 5, "bag": 4}) is False
    assert hw_1_5_can_fulfill(sample_stock, {"laptop": 1}) is False

    print("task1 (hw1_basic): все assert-тесты пройдены.")

# task2.py — Домашняя работа 9, базовый уровень.
# Задача 2. Калькулятор доставки и скидок (функции def).


# ============================================================
# Задача 2. Калькулятор доставки и скидок
# ============================================================
# Реализуем набор функций для расчёта итоговой суммы заказа.
#
# Правила:
#   - базовая доставка: base_rate (по умолчанию 300 руб.) +
#     50 руб. за каждый полный или неполный килограмм свыше 1 кг
#     (для упрощения: если weight_kg <= 1, доплата 0, иначе (weight_kg - 1) * 50);
#   - промокоды: "WELCOME10" даёт скидку 10%, "VIP20" — 20%, остальные — 0%;
#   - если сумма товаров после скидки >= free_from (по умолчанию 3000),
#     доставка становится бесплатной (0.0).
#
# Подзадачи:
#   2.1. Посчитать стоимость доставки по весу weight_kg и base_rate=300.0.
#   2.2. По строке промокода code (по умолчанию "") вернуть долю скидки (0.10, 0.20, 0.0).
#   2.3. Применить скидку к сумме товаров subtotal.
#   2.4. Посчитать финальную сумму заказа (товары со скидкой + доставка с учётом порога
#        бесплатной доставки free_from=3000.0), округлив до 2 знаков.
#   2.5. Сформировать строку чека вида "Total: <сумма> RUB".


def hw_2_1_delivery_cost(weight_kg: float, base_rate: float = 300.0) -> float:
    """Вернуть стоимость доставки по весу."""
    # Проверка: если вес меньше килограмма, то возвращается только базовая стоимость
    if weight_kg <= 1:
        return base_rate
    # Иначе: вес минус 1 умножается на 50 и прибавляется к базовой стоимости
    else:
        return base_rate + (weight_kg - 1) * 50


def hw_2_2_promo_discount(code: str = "") -> float:
    """Вернуть размер скидки (0.10, 0.20 или 0.0) по промокоду."""
    # Проводится проверка промокодов. Если нет совпадений, то скидка 0
    if code == "WELCOME10":
        return 0.10
    elif code == "VIP20":
        return 0.20
    else:
        return 0.0


def hw_2_3_apply_discount(subtotal: float, code: str = "") -> float:
    """Вернуть сумму товаров после применения промокода."""
    # Используется предыдущая функция для определения размера скидки
    # Сумма пересчитывается с учетом скидки
    return subtotal * (1 - hw_2_2_promo_discount(code))


def hw_2_4_final_total(
    subtotal: float,
    weight_kg: float,
    code: str = "",
    free_from: float = 3000.0,
) -> float:
    """Вернуть итоговую стоимость заказа с доставкой (round до 2 знаков)."""
    # Сначала рассчитывается стоимость заказа с учетом скидки, но без доставки
    # Используется предыдущая функция
    total = hw_2_3_apply_discount(subtotal, code)
    # Если сумма больше установленного лимита, то доставка бесплатна
    # Возвращается та же сумма, округленная до двух знаков
    if total > free_from:
        return round(total, 2)
    # Если сумма меньше лимита, то к ней добавляется расчет доставки
    # Используется предыдущая функция
    # Сумма также округляется до двух знаков после запятой
    else:
        return round(total + hw_2_1_delivery_cost(weight_kg), 2)


def hw_2_5_receipt_line(
    subtotal: float,
    weight_kg: float,
    code: str = "",
) -> str:
    """Вернуть строку 'Total: <сумма> RUB'."""
    # Используется предыдущая функция для расчета окончательной стоимости
    # Используется f-строка для форматирования
    return f"Total: {hw_2_4_final_total(subtotal, weight_kg, code)} RUB"


# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    assert hw_2_1_delivery_cost(0.8) == 300.0
    assert hw_2_1_delivery_cost(3.0) == 400.0
    assert hw_2_1_delivery_cost(2.0, base_rate=250.0) == 300.0

    assert hw_2_2_promo_discount("WELCOME10") == 0.10
    assert hw_2_2_promo_discount("VIP20") == 0.20
    assert hw_2_2_promo_discount("NONE") == 0.0
    assert hw_2_2_promo_discount() == 0.0

    assert hw_2_3_apply_discount(1000.0, "WELCOME10") == 900.0
    assert hw_2_3_apply_discount(1000.0) == 1000.0

    assert hw_2_4_final_total(1000.0, 2.0, "WELCOME10") == 1250.0
    assert hw_2_4_final_total(4000.0, 5.0, "VIP20") == 3200.0
    assert hw_2_5_receipt_line(1000.0, 1.0) == "Total: 1300.0 RUB"

    print("task2 (hw1_basic): все assert-тесты пройдены.")

# task3.py — Домашняя работа 9, базовый уровень.
# Задача 3. Безопасный конвертер данных (обработка ошибок).


# ============================================================
# Задача 3. Безопасный конвертер данных
# ============================================================
# При чтении пользовательских анкет и таблиц часто встречаются
# пустые строки, опечатки и выходы за границы списка.
#
# Подзадачи:
#   3.1. Преобразовать строку s в int; при ValueError или TypeError
#        вернуть значение default (по умолчанию 0).
#   3.2. Безопасно вернуть элемент списка items по индексу idx;
#        при IndexError вернуть None.
#   3.3. Из словаря data взять ключ key и преобразовать значение в float;
#        при KeyError, ValueError или TypeError вернуть None.
#   3.4. Принять список строк raw_values и вернуть список только тех целых
#        чисел, которые успешно преобразовались через int().
#   3.5. Разделить сумму корректных целых чисел из raw_values на их количество;
#        если корректных чисел нет (ZeroDivisionError), вернуть 0.0.


def hw_3_1_safe_int(s, default: int = 0) -> int:
    """Вернуть int(s) или default при ValueError / TypeError."""
    # Попытка привести строку к целочисленному типу
    try:
        return int(s)
    # Исключения для ошибок
    except (ValueError, TypeError):
        # В случае ошибки возвращается значение по умолчанию
        return default


def hw_3_2_safe_index(items: list, idx: int):
    """Вернуть items[idx] или None при IndexError."""
    # Попытка вернуть элемент по индексу из списка
    try:
        return items[idx]
    # Если такого индекса нет, то возвращается None
    except IndexError:
        return None


def hw_3_3_extract_float(data: dict, key: str) -> float | None:
    """Вернуть float(data[key]) или None при отсутствии ключа / ошибке типа."""
    # Попытка привести значение по ключу к типу с плавающей точкой
    try:
        return float(data[key])
    # Если возникает ошибка, функция возвращает None 
    except (KeyError, ValueError, TypeError):
        return None


def hw_3_4_parse_ints(raw_values: list[str]) -> list[int]:
    """Вернуть список успешно распознанных целых чисел."""
    # Создается пустой список для записи распознанных чисел
    res = []
    # Цикл идет по каждому элементу списка
    for x in raw_values:
        # Попытка привести каждый элемент к целочисленному типу
        try:
            # Если попытка успешная, то элемент добавляется в список
            res.append(int(x))
        # Ошибка пропускается, ничего не возвращается
        except (ValueError, TypeError):
            pass
    # Функция возвращает список распознанных чисел
    return res
            


def hw_3_5_safe_average(raw_values: list[str]) -> float:
    """Вернуть среднее распознанных чисел или 0.0, если их нет."""
    # Создается список распознанных чисел, используется предыдущая функция
    nums = hw_3_4_parse_ints(raw_values)
    # Если список пустой, то возвращается 0.0, иначе - считается среднее
    return 0.0 if not nums else sum(nums)/len(nums)


# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    assert hw_3_1_safe_int("42") == 42
    assert hw_3_1_safe_int("abc", -1) == -1
    assert hw_3_1_safe_int(None, 0) == 0

    assert hw_3_2_safe_index(["a", "b"], 1) == "b"
    assert hw_3_2_safe_index(["a", "b"], 5) is None

    assert hw_3_3_extract_float({"price": "19.5"}, "price") == 19.5
    assert hw_3_3_extract_float({"price": "free"}, "price") is None
    assert hw_3_3_extract_float({}, "price") is None

    assert hw_3_4_parse_ints(["10", "x", "20", "", "-6"]) == [10, 20, -6]
    assert hw_3_5_safe_average(["10", "bad", "20"]) == 15.0
    assert hw_3_5_safe_average(["bad", "none"]) == 0.0

    print("task3 (hw1_basic): все assert-тесты пройдены.")

# task4.py — Домашняя работа 9, базовый уровень.
# Задача 4. Стандартная библиотека Python (math, collections, json).


# ============================================================
# Задача 4. Стандартная библиотека Python
# ============================================================
# Практикуем использование встроенных модулей math, collections и json.
#
# Подзадачи:
#   4.1. По числу предметов total_items и вместимости одной коробки box_size
#        вернуть минимальное число коробок (округление вверх math.ceil).
#   4.2. По координатам двух точек (x1, y1) и (x2, y2) вернуть евклидово
#        расстояние между ними, округлённое до 2 знаков.
#   4.3. С помощью collections.Counter вернуть список из k самых частых
#        элементов списка items в виде пар (элемент, частота).
#   4.4. Принять JSON-строку с настройками пользователя и вернуть значение
#        ключа "theme" (или "light", если ключа нет).
#   4.5. Упаковать словарь result в отсортированную JSON-строку
#        (sort_keys=True).

from collections import Counter
import json
import math


def hw_4_1_boxes_needed(total_items: int, box_size: int) -> int:
    """Вернуть минимальное число коробок через math.ceil."""
    return math.ceil(total_items / box_size)


def hw_4_2_distance(x1: float, y1: float, x2: float, y2: float) -> float:
    """Вернуть расстояние между точками, округлённое до 2 знаков."""
    # Координаты передаются в виде кортежей, 
    # используются встроенные функции для расстояния и округления
    return round(math.dist((x1, y1), (x2, y2)), 2)


def hw_4_3_top_k(items: list, k: int) -> list[tuple]:
    """Вернуть k самых частых элементов через Counter.most_common(k)."""
    return Counter(items).most_common(k)


def hw_4_4_read_theme(config_json: str) -> str:
    """Распарсить JSON и вернуть значение 'theme' или 'light'."""
    return json.loads(config_json).get("theme", "light")


def hw_4_5_to_json(result: dict) -> str:
    """Преобразовать словарь в JSON-строку с sort_keys=True."""
    return json.dumps(result, sort_keys=True)


# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    assert hw_4_1_boxes_needed(25, 10) == 3
    assert hw_4_1_boxes_needed(20, 10) == 2
    assert hw_4_1_boxes_needed(0, 10) == 0

    assert hw_4_2_distance(0, 0, 3, 4) == 5.0
    assert hw_4_2_distance(1, 1, 2, 2) == 1.41

    assert hw_4_3_top_k(["a", "b", "a", "c", "a", "b"], 2) == [("a", 3), ("b", 2)]

    assert hw_4_4_read_theme('{"theme": "dark", "lang": "ru"}') == "dark"
    assert hw_4_4_read_theme('{"lang": "ru"}') == "light"

    assert hw_4_5_to_json({"b": 2, "a": 1}) == '{"a": 1, "b": 2}'

    print("task4 (hw1_basic): все assert-тесты пройдены.")