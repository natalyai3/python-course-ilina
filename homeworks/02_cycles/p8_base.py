# p8_task1.py — Домашняя работа 8, базовый уровень.
# Задача 1. Журнал сервиса: парсинг лога и сводка по пользователям.
#
# На вход подаётся список строк лога. Формат строки:
#     "<timestamp> <user> <action>"
# например:
#     "10:00 alice login"
#     "10:01 bob upload"
#     "10:02 alice logout"
#
# Подзадачи:
#   1.1. Вернуть список кортежей (timestamp, user, action).
#   1.2. Вернуть множество пользователей, встречающихся в логе.
#   1.3. Вернуть словарь {user: количество строк} (через while по индексам).
#   1.4. Вернуть список пользователей в порядке первого появления
#        (использовать enumerate и множество seen).
#   1.5. Вернуть кортеж (самый активный пользователь, число строк);
#        при равенстве — тот, кто встретился раньше.


def log_parse(lines: list[str]) -> list[tuple[str, str, str]]:
    # Используется генератор списков
    # В список записывается кортеж из разделенной по пробелам строки лога (.split())
    return [tuple(log.split()) for log in lines]


def log_users(lines: list[str]) -> set[str]:
    """Множество пользователей из лога."""
    # Используется генератор множеств (по аналогии со списками)
    # В множество записывается второй элемент каждого кортежа,
    # полученного от функции log_parse()
    return set(x[1] for x in log_parse(lines))


def log_counts(lines: list[str]) -> dict[str, int]:
    """Сколько строк у каждого пользователя (while по индексам)."""
    # Используется предыдущая функция для получения списка кортежей по строке
    logs_list = log_parse(lines)
    # Создается пустой словарь для записи результата
    res = {}
    # Обнуляется счетчик индекса
    i = 0
    # Цикл выполняется, пока счетчик индекса меньше значения длины списка с кортежами
    while i < len(logs_list):
        # Для удобства имя пользователя записывается в отдельную переменную
        # Обращение ко второму элементу кортежа i-го элемента списка
        current_user = logs_list[i][1]
        # Если имя уже находится в словаре
        if  current_user in res:
            # То к его значению по ключу этого имени прибавляется 1
            res[logs_list[i][1]] += 1
        else:
            # Если имени в ключах нет, то в словарь добавляется имя как ключ и 1 как значение
            res[current_user] = 1
        # Обновляется счетчик индекса
        i += 1
    return res 



def log_first_seen(lines: list[str]) -> list[str]:
    """Пользователи в порядке первого появления (enumerate + seen)."""
    # Создаётся пустой список для сохранения увиденных имен
    seen = []
    # Цикл идет по каждому кортежу из списка кортежей (функция log_parse())
    for log in log_parse(lines):
        # Если имя из лога ещё не добавлено в увиденные, то оно добавляется
        # Обращение к элементу кортежа по индексу 1
        if log[1] not in seen:
            seen.append(log[1])
    return seen


def log_top_user(lines: list[str]) -> tuple[str, int]:
    """Самый активный пользователь и число его строк."""
    # .items() возвращает кортежи (ключ, значение) для словаря
    # В функцию max() передается ключ - второй элемент кортежа (значение)
    return max(log_counts(lines).items(), key=lambda x: x[1])


# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    LOG = [
        "10:00 alice login",
        "10:01 bob upload",
        "10:02 alice logout",
        "10:03 carol login",
        "10:04 alice upload",
    ]

    assert log_parse(LOG) == [
        ("10:00", "alice", "login"),
        ("10:01", "bob", "upload"),
        ("10:02", "alice", "logout"),
        ("10:03", "carol", "login"),
        ("10:04", "alice", "upload"),
    ]
    assert log_parse([]) == []

    assert log_users(LOG) == {"alice", "bob", "carol"}
    assert log_users([]) == set()

    assert log_counts(LOG) == {"alice": 3, "bob": 1, "carol": 1}
    assert log_counts([]) == {}

    assert log_first_seen(LOG) == ["alice", "bob", "carol"]
    assert log_first_seen([]) == []

    assert log_top_user(LOG) == ("alice", 3)
    assert log_top_user(["1 x a", "2 y b"]) == ("x", 1)
    assert log_top_user(["1 x a", "2 y b", "3 x c", "4 y d"]) == ("x", 2)

    print("p8_task1 (base): все assert-тесты пройдены.")

    # p8_task2.py — Домашняя работа 8, базовый уровень.
# Задача 2. Инвентаризация склада: множества тегов и пересечения.
#
# Есть словарь поставок: {поставка: множество тегов}.
# Например:
#     SUPPLIES = {
#         "A": {"fruit", "red"},
#         "B": {"fruit", "yellow"},
#         "C": {"veg", "green"},
#     }
#
# Подзадачи:
#   2.1. Вернуть множество всех тегов (объединение).
#   2.2. Вернуть множество тегов, общих для всех поставок.
#   2.3. Вернуть кортеж (тег, число поставок) для тега,
#        встречающегося чаще всех; при равенстве — лексикографически меньший.
#   2.4. Вернуть список поставок, у которых есть тег "fruit"
#        (в порядке ключей словаря, через enumerate).
#   2.5. Вернуть словарь {поставка: число тегов только у неё}
#        (теги, которых нет ни в одной другой поставке).


def all_tags(supplies: dict[str, set[str]]) -> set[str]:
    """Объединение всех тегов."""
    # Используется генератор множеств с вложенным циклом
    # Цикл идет по строке и по каждому элементу множества в строке
    # В множестве остаются только уникальные элементы, дубликаты удаляются
    return {x for row in supplies.values() for x in row}


def common_tags(supplies: dict[str, set[str]]) -> set[str]:
    """Пересечение тегов всех поставок."""
    # Т.к. в данных может быть пустой словарь, добавлена проверка (чтобы не получить ошибку list index out of range)
    # Если изначальный словарь пустой, то возвращается пустое множество
    if not supplies:
        return set()
    else:
        # Получаем список всех множеств тегов из словаря с помощью .values()
        values_list = list(supplies.values())
        # Добавляем в множество первый элемент (множество) из списка,
        # т.к. пересечение пустого множества с другим даёт пустое множество всегда
        res = values_list[0]
        # Затем по остальным элементам списка (множествам) идёт цикл
        for row in values_list[1:]:
            # В результат добавляется пересечение множества из цикла с исходным
            res = res & row
        return res


def most_common_tag(supplies: dict[str, set[str]]) -> tuple[str, int]:
    """Самый частый тег и число поставок с ним."""
    # Сначала получаем список всех множеств из словаря
    set_list = list(supplies.values())
    # Затем распаковываем каждое множество, получаем плоский список
    values_list = [x for s in set_list for x in s]
    # Создаем список кортежей (тег, вхождения)
    counts_list = [(x, values_list.count(x)) for x in values_list]
    # Выбираем максимальное значение по второму элементу каждого кортежа (задано с помощью lambda)
    return max(counts_list, key=lambda x: x[1])


def supplies_with_fruit(supplies: dict[str, set[str]]) -> list[str]:
    """Поставки с тегом 'fruit' в порядке ключей."""
    # Используется генератор списков с условием
    # .items() отдаёт кортеж (ключ, значения - множество)
    # Цикл проходит по каждому кортежу, заносит в итоговый список ключ, если в значениях есть "fruit"
    return [x[0] for x in supplies.items() if "fruit" in x[1]]


def unique_tag_counts(supplies: dict[str, set[str]]) -> dict[str, int]:
    """Сколько уникальных (только у этой поставки) тегов у каждой поставки."""
    # Создаётся пустой словарь для записи результата
    res = {}
    # Цикл идет по ключу и множеству тегов в словаре
    for supply, tags in supplies.items():
        # Внутри цикла создается пустое множество, куда будут включаться элементы, кроме текущей поставки
        others_set = set()
        # Ещё один цикл идет снова по ключу и множеству в словаре
        for supply_2, tags_2 in supplies.items():
            # Если поставка внутреннего цикла не совпадает с поставкой из внешнего,
            # то в множество добавляется множество из внутреннего цикла
            if supply_2 != supply:
                others_set = others_set | tags_2
        # В словарь по ключу поставки из внешнего цикла добавляется длина множества,
        # равного разнице множества тегов внешней поставке и множества тегов, собранных
        # на внутреннем цикле, так остаются уникальные элементы каждой поставки
        res[supply] = len(tags - others_set)
    return res



# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    SUPPLIES = {
        "A": {"fruit", "red"},
        "B": {"fruit", "yellow"},
        "C": {"veg", "green"},
    }

    assert all_tags(SUPPLIES) == {"fruit", "red", "yellow", "veg", "green"}
    assert all_tags({}) == set()

    assert common_tags(SUPPLIES) == set()
    assert common_tags({"A": {"x", "y"}, "B": {"x"}}) == {"x"}
    assert common_tags({"A": {"x"}}) == {"x"}
    assert common_tags({}) == set()

    assert most_common_tag(SUPPLIES) == ("fruit", 2)
    assert most_common_tag({"A": {"x", "y"}, "B": {"x"}}) == ("x", 2)

    assert supplies_with_fruit(SUPPLIES) == ["A", "B"]
    assert supplies_with_fruit({"A": {"veg"}, "B": {"fruit"}}) == ["B"]

    assert unique_tag_counts(SUPPLIES) == {"A": 1, "B": 1, "C": 2}
    assert unique_tag_counts({"A": {"x"}, "B": {"x"}}) == {"A": 0, "B": 0}

    print("p8_task2 (base): все assert-тесты пройдены.")

    # p8_task3.py — Домашняя работа 8, базовый уровень.
# Задача 3. Очередь задач: кортежи и while.
#
# Очередь задач — список кортежей (id, приоритет, описание).
# Приоритет — целое число, чем меньше, тем важнее.
#
# Подзадачи:
#   3.1. Вернуть кортеж (самый важный id, описание)
#        по минимальному приоритету; при равенстве — меньший id.
#   3.2. Вернуть список id в порядке выполнения
#        (сортировка по (приоритет, id), через while построить результат).
#   3.3. Вернуть словарь {приоритет: количество задач}.
#   3.4. Вернуть кортеж (id, описание) первой задачи,
#        у которой описание содержит слово "urgent".
#        Если таких нет — вернуть (None, None).
#   3.5. Вернуть список описаний задач с приоритетом <= порога threshold
#        в порядке исходной очереди (через enumerate).


def next_task(tasks: list[tuple[int, int, str]]) -> tuple[int, str]:
    """Самый важный id и описание."""
    # Добавлена проверка: если список пустой, то функция возвращает None, None (иначе min() покажет ошибку)
    if not tasks:
        return None, None
    else:
        # Если список не пустой, то записывается кортеж с высшим приоритетом
        # Поиск минимального по кортежам списка: с помощью lambda задаётся элемент для сравнения
        # Элемент для сравнения в данном случае - кортеж (приоритет, id)
        # Так при равенстве приоритетов функция будет обращаться к значению id
        priority = min(tasks, key=lambda x: (x[1], x[0]))
        # Функция возвращает кортеж из двух элементов (id, описание). Обращение по индексам к кортежу
        return priority[0], priority[2]


def execution_order(tasks: list[tuple[int, int, str]]) -> list[int]:
    """Порядок выполнения: сортировка по (приоритет, id), собрать через while."""
    # Список задач сортируется на месте по ключу (задан lambda): (приоритет, id)
    tasks_sorted = sorted(tasks, key=lambda x: (x[1], x[0]))
    # Создается пустой список для записи результата
    id_list = []
    # Обнуляется счетчик
    i = 0
    # Цикл выполняется, пока счетчик не равен длине списка с задачами
    while i < len(tasks_sorted):
        # В список результата добавляются id (обращение по индексу к кортежу)
        # в отсортированном по важности порядке
        id_list.append(tasks_sorted[i][0])
        # Счетчик обновляется
        i += 1
    return id_list

def priority_counts(tasks: list[tuple[int, int, str]]) -> dict[int, int]:
    """Сколько задач на каждый приоритет."""
    # Сначала получаем список уникальных приоритетов
    # Используется генератор множества (так останутся только уникальные значения без дубликатов)
    # Множество превращается в список
    unique_prior = list(set(x[1] for x in tasks))
    # Затем создается словарь, где ключи - уникальные приоритеты, а значения - нули
    res = {prior: 0 for prior in unique_prior}
    # Цикл идет по каждой задаче из списка задач
    for task in tasks:
        # Второй элемент кортежа - приоритет - совпадает с ключом словаря,
        # поэтому к соответствующему по ключу значению прибавляется 1
        res[task[1]] += 1
    return res


def first_urgent(tasks: list[tuple[int, int, str]]) -> tuple[int | None, str | None]:
    """Первая задача со словом 'urgent' в описании."""
    # По умолчанию в результат записывается кортеж (None, None)
    # Если цикл ниже найдет слово urgent, то кортеж перезапишется
    res = (None, None)
    # Цикл идет по каждому кортежу в списке задач
    for task in tasks:
        # Если нужное слово встречается в третьем элементе кортежа,
        if "urgent" in task[2]:
            # то результат перезаписывается: (первый элемент, третий элемент)
            res = (task[0], task[2])
            # После этого выполнение цикла прекращается, так находится только первое вхождение
            break
    return res


def descriptions_upto(tasks: list[tuple[int, int, str]], threshold: int) -> list[str]:
    """Описания задач с приоритетом <= threshold в исходном порядке."""
    # enumerate() здесь является излишним, поэтому индекс заменен на _
    # Используется генератор списка с условием
    # Цикл идет по каждому кортежу, проверяет второй элемент и при соответствии условий добавляет в список третий элемент
    return [task[2] for _, task in enumerate(tasks) if task[1] <= threshold]


# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    TASKS = [
        (3, 5, "cleanup"),
        (1, 2, "urgent fix login"),
        (2, 2, "review PR"),
        (4, 1, "urgent deploy"),
    ]

    assert next_task(TASKS) == (4, "urgent deploy")
    assert next_task([(2, 3, "b"), (1, 3, "a")]) == (1, "a")
    assert next_task([]) == (None, None)

    assert execution_order(TASKS) == [4, 1, 2, 3]
    assert execution_order([]) == []

    assert priority_counts(TASKS) == {1: 1, 2: 2, 5: 1}
    assert priority_counts([]) == {}

    assert first_urgent(TASKS) == (1, "urgent fix login")
    assert first_urgent(TASKS) == (1, "urgent fix login")
    assert first_urgent(TASKS) == (1, "urgent fix login")
    assert first_urgent([(1, 1, "calm")]) == (None, None)

    assert descriptions_upto(TASKS, 2) == ["urgent fix login", "review PR", "urgent deploy"]
    assert descriptions_upto(TASKS, 0) == []

    print("p8_task3 (base): все assert-тесты пройдены.")

    # p8_task4.py — Домашняя работа 8, базовый уровень.
# Задача 4. Лог-файл на диске: запись, чтение, сводка.
#
# Работаем с файлом во временной директории (tempfile),
# чтобы не зависеть от текущего каталога.
#
# Подзадачи:
#   4.1. Записать строки в файл (каждая — с переводом строки).
#   4.2. Прочитать все строки файла в список (без переводов строк).
#   4.3. Вернуть число непустых строк в файле.
#   4.4. Дописать строку в конец файла (режим "a").
#   4.5. Вернуть словарь {первое слово строки: количество строк}
#        по непустым строкам файла.


def write_lines(path: str, lines: list[str]) -> None:
    """Записать строки в файл, каждая с переводом строки."""
    # Файл открывается в режиме записи
    with open(path, "w") as f:
        # Цикл идет по каждой строке из списка
        for l in lines:
            # Каждая строка записывается в файл, добавляется знак перехода на другую строку
            f.write(l + "\n")


def read_lines(path: str) -> list[str]:
    """Прочитать строки файла без символов перевода строки."""
    # Файл открывается в режиме чтения 
    with open(path, "r") as f:
        # В переменную считывается список строк файла (readlines())
        lines = f.readlines()
    # Строки считались вместе с символами переноса строки,
    # поэтому используется генератор списка, где у каждого элемента обрезаются пробелы по краям (метод строки .strip())
    return [l.strip() for l in lines]


def count_nonempty(path: str) -> int:
    """Число непустых строк в файле."""
    # В список записываются строки из файла (с помощью функции read_lines())
    lines = read_lines(path)
    # Из длины списка вычитаются вхождения пустых строк (методы len(), .count())
    return len(lines) - lines.count("")


def append_line(path: str, line: str) -> None:
    """Дописать строку в конец файла."""
    # Файл открывается в режиме append - добавление в конец
    with open(path, "a") as f:
        # Нужная строка дописывается в файл
        f.write(line)


def first_word_counts(path: str) -> dict[str, int]:
    """{первое слово: количество строк} по непустым строкам."""
    # Файл открывается в формате чтения
    with open(path, "r") as f:
        # Строки файла считываются в список
        info = f.readlines()
    # Создается словарь для записи результата
    res = {}
    # Цикл идет по каждой строке
    for x in info:
        # Если после обрезки пробелов по краям (.strip()) строка не пустая, то
        if x.strip():
            # строка делится по пробелу (.split()) в список, берется первый элемент (имя)
            word = x.split()[0]
            # Если в словаре ещё нет такого ключа, то ключ создается со значением 0
            # Затем счетчик вхождений обновляется на +1
            res[word] = res.get(word, 0) + 1
    return res


# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    import os
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "log.txt")

        write_lines(path, ["alice login", "bob upload", "", "alice logout"])
        assert os.path.exists(path)

        assert read_lines(path) == ["alice login", "bob upload", "", "alice logout"]
        assert count_nonempty(path) == 3

        append_line(path, "carol login")
        assert read_lines(path)[-1] == "carol login"

        assert first_word_counts(path) == {"alice": 2, "bob": 1, "carol": 1}

        # перезапись
        write_lines(path, ["only one"])
        assert read_lines(path) == ["only one"]
        assert count_nonempty(path) == 1

        # пустой файл
        write_lines(path, [])
        assert read_lines(path) == []
        assert count_nonempty(path) == 0
        assert first_word_counts(path) == {}

    print("p8_task4 (base): все assert-тесты пройдены.")

    # p8_task5.py — Домашняя работа 8, базовый уровень.
# Задача 5. Отчёт по сессиям: кортежи + множества + while.
#
# Сессии — список кортежей (user, start, end), где start/end — int (минуты).
# Например: ("alice", 0, 30), ("bob", 10, 20), ("alice", 40, 50).
#
# Подзадачи:
#   5.1. Вернуть кортеж (общая длительность, число сессий).
#   5.2. Вернуть словарь {user: суммарная длительность}.
#   5.3. Вернуть множество пользователей, у которых была
#        хотя бы одна сессия короче 15 минут.
#   5.4. Вернуть кортеж (user, длительность) самой длинной сессии;
#        при равенстве — лексикографически меньший user.
#   5.5. Вернуть True, если интервалы всех сессий корректны (start <= end),
#        иначе False. Проверить через while по индексам.


def total_and_count(sessions: list[tuple[str, int, int]]) -> tuple[int, int]:
    """Общая длительность и число сессий."""
    # Сначала создается список с длительностями каждой сессии
    # Используется генератор списков
    duration = [(user[2] - user[1]) for user in sessions]
    # Функция возвращает сумму значений получившегося списка и его длину
    return sum(duration), len(duration)


def duration_by_user(sessions: list[tuple[str, int, int]]) -> dict[str, int]:
    """Суммарная длительность по пользователям."""
    # Создается пустой словарь для записи результата
    res = {}
    # Цикл идет по каждому логу
    for log in sessions:
        # Сначала идет обращение к значению по ключу (первый элемент кортежа - имя)
        # Метод .get() достает значение, которое уже есть в словаре по этому ключу или возвращает ноль, если ключа нет
        # В таком случае не возникает ошибки и недостающий ключ тут же создается
        # К значению по ключу прибавляется разница между значениями start и end
        res[log[0]] = res.get(log[0], 0) + log[2] - log[1]
    return res


def short_session_users(sessions: list[tuple[str, int, int]], limit: int = 15) -> set[str]:
    """Пользователи с хотя бы одной сессией короче limit."""
    # Используется генератор множеств, цикл идет по элементам списка сессий (кортежам)
    # В множество записываются пользователи (первый элемент),
    # у которых разница между третьим (окончание) и вторым элементом (старт) меньше указанного лимита
    return set(x[0] for x in sessions if x[2] - x[1] < limit)


def longest_session(sessions: list[tuple[str, int, int]]) -> tuple[str | None, int]:
    """Самая длинная сессия: (user, длительность)."""
    # Проверка того, что список сессий не пустой
    # Если пустой, то возвращается None, 0
    if not sessions:
        return None, 0
    else:
        # Максимальное значение в данном случае высчитывается через минимальное 
        # в списке по ключу разности (длительности) и при равенстве - по ключу имени
        # разность берется со знаком минус, т. е. чем положительная разность больше, тем она меньше в отрицательном диапазоне
        max_session = min(sessions, key=lambda x: (-(x[2] - x[1]), x[0]))
        # Возвращается имя (первый элемент лога) и разница третьего и второго элементов лога
        return max_session[0], max_session[2] - max_session[1]


def sessions_valid(sessions: list[tuple[str, int, int]]) -> bool:
    """True, если у всех сессий start <= end."""
    # Используется функция all() для проверки: все значения соответствуют условию
    # Проверяется каждый элемент кортежа и второй и третий элементы в нём
    return all(x[1] <= x[2] for x in sessions)


# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    SESSIONS = [
        ("alice", 0, 30),
        ("bob", 10, 20),
        ("alice", 40, 50),
        ("carol", 5, 8),
    ]

    assert total_and_count(SESSIONS) == (30 + 10 + 10 + 3, 4)
    assert total_and_count([]) == (0, 0)

    assert duration_by_user(SESSIONS) == {"alice": 40, "bob": 10, "carol": 3}
    assert duration_by_user([]) == {}

    assert short_session_users(SESSIONS) == {"alice", "bob", "carol"}
    assert short_session_users(SESSIONS, limit=5) == {"carol"}
    assert short_session_users([]) == set()

    assert longest_session(SESSIONS) == ("alice", 30)
    assert longest_session([("b", 0, 10), ("a", 0, 10)]) == ("a", 10)
    assert longest_session([]) == (None, 0)

    assert sessions_valid(SESSIONS) is True
    assert sessions_valid([("a", 5, 5)]) is True
    assert sessions_valid([("a", 10, 5)]) is False
    assert sessions_valid([]) is True

    print("p8_task5 (base): все assert-тесты пройдены.")