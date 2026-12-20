# task1.py — Домашняя работа 10, базовый уровень.
# Задача 1. Карточка позиции и корзина покупателя (простые классы ООП).


# ============================================================
# Задача 1. Карточка позиции и корзина покупателя
# ============================================================
# Моделируем корзину онлайн-магазина с помощью двух простых классов.
#
# Подзадачи:
#   1.1. В классе CartItem(name, price, qty=1) сохранить атрибуты
#        self.name, self.price, self.qty.
#   1.2. В CartItem реализовать метод subtotal(), возвращающий price * qty,
#        и метод __str__(), возвращающий строку "<name> x<qty> = <subtotal>".
#   1.3. В классе Cart() инициализировать пустой список позиций self.items = []
#        и метод add_item(item: CartItem).
#   1.4. В Cart реализовать метод total_units() (сумма qty всех позиций)
#        и метод total_cost() (сумма subtotal() всех позиций).
#   1.5. В Cart реализовать метод clear(), очищающий корзину.


class CartItem:
    def __init__(self, name: str, price: float, qty: int = 1):
        # Создаются атрибуты
        self.name = name
        self.price = price
        self.qty = qty

    def subtotal(self) -> float:
        """Вернуть стоимость позиции price * qty."""
        return self.price * self.qty

    def __str__(self) -> str:
        """Вернуть строку '<name> x<qty> = <subtotal>'."""
        # Используется предыдущая функция для подсчета стоимости
        return f"{self.name} x{self.qty} = {CartItem.subtotal(self)}"


class Cart:
    def __init__(self):
        self.items = []

    def add_item(self, item: CartItem) -> None:
        """Добавить позицию item в корзину."""
        # Добавление с помощью метода списка
        self.items.append(item)

    def total_units(self) -> int:
        """Вернуть общее число единиц товаров в корзине."""
        # Используется генератор списка, чтобы сохранить количество товара для каждой позиции в корзине
        # Затем элементы списка суммируются
        return sum([item.qty for item in self.items])

    def total_cost(self) -> float:
        """Вернуть общую стоимость корзины."""
        # Используется генератор списка, где к каждой позиции в корзине применяется функция subtotal()
        # класса CartItem. Затем стоимости суммируются
        return sum([item.subtotal() for item in self.items])

    def clear(self) -> None:
        """Очистить список позиций корзины."""
        # Чтобы очистить корзину, переменная пересоздается с пустым списком
        self.items = []


# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    p1 = CartItem("Pen", 50.0, 3)
    p2 = CartItem("Book", 400.0)
    assert p1.subtotal() == 150.0
    assert p2.qty == 1 and p2.subtotal() == 400.0
    assert str(p1) == "Pen x3 = 150.0"

    cart = Cart()
    assert cart.total_units() == 0 and cart.total_cost() == 0.0
    cart.add_item(p1)
    cart.add_item(p2)
    assert cart.total_units() == 4
    assert cart.total_cost() == 550.0

    c_other = Cart()
    assert c_other.total_units() == 0  # проверка отсутствия общего списка!

    cart.clear()
    assert cart.total_units() == 0 and cart.total_cost() == 0.0

    print("task1 (hw2_basic): все assert-тесты пройдены.")

# task2.py — Домашняя работа 10, базовый уровень.
# Задача 2. Базовый анализ каталога фильмов в pandas.


# ============================================================
# Задача 2. Базовый анализ каталога фильмов в pandas
# ============================================================
# Дана таблица фильмов df со столбцами:
#   "title" (str), "genre" (str), "rating" (float),
#   "budget" (float), "gross" (float).
#
# Подзадачи:
#   2.1. Вернуть кортеж (число_строк, список_названий_столбцов).
#   2.2. Вернуть DataFrame с фильмами, у которых rating >= min_rating.
#   2.3. Вернуть копию df с новым столбцом "profit" = gross - budget.
#   2.4. Посчитать средний рейтинг по каждому жанру и вернуть словарь
#        {genre: round(mean_rating, 2)}.
#   2.5. Вернуть список названий ("title") топ-n самых кассовых фильмов
#        по убыванию столбца "gross".

import pandas as pd


def hw_2_1_table_info(df: pd.DataFrame) -> tuple[int, list[str]]:
    """Вернуть (количество строк, список столбцов)."""
    # Функция len() возвращает длину датафрейма, т.е. кол-во строк
    # Функция columns возвращает названия столбцов, но в формате Series, поэтому нужно преобразование в список
    return len(df), list(df.columns)


def hw_2_2_filter_by_rating(df: pd.DataFrame, min_rating: float) -> pd.DataFrame:
    """Вернуть строки с rating >= min_rating."""
    # Используется фильтрация
    return df[df["rating"] >= min_rating]


def hw_2_3_add_profit(df: pd.DataFrame) -> pd.DataFrame:
    """Вернуть копию таблицы со столбцом 'profit' = gross - budget."""
    # Сначала создается копия исходного датасета
    df_copy = df.copy()
    # В этой копии создается новая переменная
    df_copy["profit"] = df["gross"] - df["budget"]
    return df_copy


def hw_2_4_mean_rating_by_genre(df: pd.DataFrame) -> dict[str, float]:
    """Вернуть словарь средних рейтингов по жанрам (round до 2 знаков)."""
    # Используется группировка по жанру: в значениях - среднее по рейтингам
    # Средние округляются до двух знаков после запятой с помощью метода round()
    # Объект Series конвертируется в словарь
    return dict(df.groupby("genre")["rating"].mean().round(2))


def hw_2_5_top_grossing_titles(df: pd.DataFrame, n: int = 3) -> list[str]:
    """Вернуть список названий топ-n фильмов по убыванию 'gross'."""
    # Используется сортировка по столбцу по убыванию
    # Из полученного объекта Series берется только столбец с названиями и срез в n строк
    # Объект Series конвертируется в список
    return list(df.sort_values(by="gross", ascending=False)["title"].head(n))


# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    movies = pd.DataFrame({
        "title": ["Film A", "Film B", "Film C", "Film D"],
        "genre": ["Drama", "Sci-Fi", "Drama", "Sci-Fi"],
        "rating": [8.2, 7.5, 6.8, 8.9],
        "budget": [20.0, 100.0, 15.0, 120.0],
        "gross": [80.0, 250.0, 10.0, 500.0],
    })

    assert hw_2_1_table_info(movies) == (
        4, ["title", "genre", "rating", "budget", "gross"]
    )
    assert list(hw_2_2_filter_by_rating(movies, 8.0)["title"]) == ["Film A", "Film D"]

    with_profit = hw_2_3_add_profit(movies)
    assert "profit" not in movies.columns
    assert list(with_profit["profit"]) == [60.0, 150.0, -5.0, 380.0]

    assert hw_2_4_mean_rating_by_genre(movies) == {"Drama": 7.5, "Sci-Fi": 8.2}
    assert hw_2_5_top_grossing_titles(movies, 2) == ["Film D", "Film B"]

    print("task2 (hw2_basic): все assert-тесты пройдены.")

# task3.py — Домашняя работа 10, базовый уровень.
# Задача 3. Построение базовых графиков (matplotlib и seaborn).


# ============================================================
# Задача 3. Построение базовых графиков
# ============================================================
# Тренируемся создавать типовые графики с подписями осей и сохранением.
#
# Подзадачи:
#   3.1. Построить линейный график days vs temps с заголовком "Temperature",
#        подписью оси X "Day" и оси Y "Celsius". Вернуть ax.
#   3.2. Построить столбчатую диаграмму cities vs counts с заголовком "Users".
#        Вернуть ax.
#   3.3. Построить гистограмму sns.histplot(data=df, x=col, bins=bins, ax=ax)
#        с заголовком f"Distribution of {col}". Вернуть ax.
#   3.4. Сохранить переданную фигуру fig в файл out_path и вернуть True,
#        если файл успешно записан и имеет размер > 0 байт.

import os
import tempfile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def hw_3_1_line_chart(days: list[int], temps: list[float]):
    """Построить линейный график температуры и вернуть ax."""
    fig, ax = plt.subplots()
    ax.plot(days, temps)
    ax.set_xlabel("Day")
    ax.set_ylabel("Celsius")
    ax.set_title("Temperature")
    return ax



def hw_3_2_bar_chart(cities: list[str], counts: list[int]):
    """Построить столбчатый график с заголовком 'Users' и вернуть ax."""
    fig, ax = plt.subplots()
    ax.bar(cities, counts)
    ax.set_title("Users")
    return ax


def hw_3_3_hist_chart(df: pd.DataFrame, col: str, bins: int = 5):
    """Построить sns.histplot по столбцу col и вернуть ax."""
    fig, ax = plt.subplots()
    # Параметры из фукнции передаются в параметры гистограммы
    ax = sns.histplot(data=df, x=col, bins=bins, ax=ax)
    ax.set_title(f"Distribution of {col}")
    return ax


def hw_3_4_save_figure(fig, out_path: str) -> bool:
    """Сохранить fig в out_path и проверить, что файл непустой."""
    fig.savefig(out_path)
    # Функция возвраащет булевый результат проверки:
    # существует ли путь и размер файла (если больше нуля, то непустой)
    return os.path.exists(out_path) and os.path.getsize(out_path) > 0


# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    ax1 = hw_3_1_line_chart([1, 2, 3], [15.0, 18.5, 17.0])
    assert ax1.get_title() == "Temperature"
    assert ax1.get_xlabel() == "Day" and ax1.get_ylabel() == "Celsius"
    assert len(ax1.lines) == 1

    ax2 = hw_3_2_bar_chart(["Berlin", "Paris"], [120, 95])
    assert ax2.get_title() == "Users" and len(ax2.patches) == 2

    df_scores = pd.DataFrame({"score": [50, 60, 70, 80, 90, 95, 100]})
    ax3 = hw_3_3_hist_chart(df_scores, "score", bins=4)
    assert ax3.get_title() == "Distribution of score"

    with tempfile.TemporaryDirectory() as tmpdir:
        target = os.path.join(tmpdir, "out.png")
        assert hw_3_4_save_figure(ax1.figure, target) is True
        assert os.path.exists(target) and os.path.getsize(target) > 0

    plt.close("all")
    print("task3 (hw2_basic): все assert-тесты пройдены.")\

# task4.py — Домашняя работа 10, базовый уровень.
# Задача 4. Простое приложение Flask и разбор HTML в BeautifulSoup.


# ============================================================
# Задача 4. Простое приложение Flask и разбор HTML
# ============================================================
# Часть A (Flask):
#   4.1. Создать Flask-приложение с маршрутами:
#        - "/status" -> JSON {"status": "ok"}
#        - "/greet/<name>" -> строка f"Hi, {name}!"
#   4.2. Добавить в Flask-приложение (или создать новое) маршрут "/multiply":
#        читает целые query-параметры a и b (по умолчанию 1) и возвращает
#        строку str(a * b).
#
# Часть B (BeautifulSoup):
#   4.3. Из HTML-строки вернуть текст первого тега <h1> (strip=True),
#        а если тега <h1> нет — пустую строку "".
#   4.4. Извлечь список всех непустых атрибутов href из тегов <a>.
#   4.5. Найти все теги <span class="price">, перевести их текст в int
#        и вернуть сумму всех цен.

from bs4 import BeautifulSoup
from flask import Flask, jsonify, request


def hw_4_1_basic_app() -> Flask:
    """Создать Flask-приложение с маршрутами '/status' и '/greet/<name>'."""
    # Создается приложение
    app = Flask(__name__)
    # Запрос и функция для маршрута со статусом
    @app.route("/status")
    def status():
        # Возвращается словарь в формате json
        return jsonify({"status": "ok"})
    # Запрос и функция для маршрута с приветствием
    @app.route("/greet/<name>")
    def greet(name):
        return f"Hi, {name}!"
    return app


def hw_4_2_multiply_app() -> Flask:
    """Создать Flask-приложение с маршрутом '/multiply?a=...&b=...'."""
    # Создается приложение
    app = Flask(__name__)
    # Запрос и функция для умножения
    @app.route("/multiply")
    def calculate():
        # Из запроса достаются аргументы a и b или 1, если они не заданы
        # Аргументы преобразовываются из строкового в целочисленный тип
        a = int(request.args.get("a", 1))
        b = int(request.args.get("b", 1))
        # Функция возвращает текстовый результат умножения
        return str(a * b)
    return app


def hw_4_3_extract_h1(html: str) -> str:
    """Вернуть очищенный текст первого <h1> или '' при его отсутствии."""
    # Создается парсер
    soup = BeautifulSoup(html, "html.parser")
    # Достается первый тег с заголовком первого уровня
    h1 = soup.find("h1")
    # Если такого заголовка нет, то поиск вернет None
    if h1 is None:
        # В таком случае функция вернет пустую строку
        return ""
    # Если заголовок есть, то из тега достается текст и очищается по краям
    return h1.get_text(strip=True)


def hw_4_4_extract_links(html: str) -> list[str]:
    """Вернуть список всех непустых значений href у тегов <a>."""
    # Создается парсер
    soup = BeautifulSoup(html, "html.parser")
    # Создается пустой список для записи результата
    res = []
    # Цикл идет по каждой записи с тегом а
    for a in soup.find_all("a"):
        # Из записи тега достается атрибут со ссылкой
        # Если он есть, то его значение добавляется в список
        if a.get("href"):
            res.append(a.get("href"))
    return res


def hw_4_5_sum_prices(html: str) -> int:
    """Просуммировать целые числа внутри всех <span class='price'>."""
    # Создается парсер
    soup = BeautifulSoup(html, "html.parser")
    # Сумма обнуляется перед циклом
    total = 0
    # Цикл идет по каждой записи тега span с классом price
    for price in soup.find_all("span", class_="price"):
        # Значение цены извлекается из записи, очищается по краям
        p = price.get_text(strip=True)
        # Предусмотрена обработка ошибок: если значение является целым числом, то оно
        # конвертируется в целочисленный тип и суммируется с текущей суммой
        try:
            total += int(p)
        # Если происходит ошибка типа данных и преобразование невозможно, то элемент на итерации пропускается
        except ValueError:
            pass
    return total


# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    c1 = hw_4_1_basic_app().test_client()
    assert c1.get("/status").get_json() == {"status": "ok"}
    assert c1.get("/greet/Ira").get_data(as_text=True) == "Hi, Ira!"

    c2 = hw_4_2_multiply_app().test_client()
    assert c2.get("/multiply?a=6&b=7").get_data(as_text=True) == "42"
    assert c2.get("/multiply").get_data(as_text=True) == "1"

    assert hw_4_3_extract_h1("<div><h1> Welcome </h1></div>") == "Welcome"
    assert hw_4_3_extract_h1("<div><p>No header</p></div>") == ""

    links_html = '<a href="/home">Home</a><a>Empty</a><a href="https://hse.ru">HSE</a>'
    assert hw_4_4_extract_links(links_html) == ["/home", "https://hse.ru"]

    prices_html = (
        '<div><span class="price">150</span>'
        '<span class="old">200</span>'
        '<span class="price"> 350 </span></div>'
    )
    assert hw_4_5_sum_prices(prices_html) == 500

    print("task4 (hw2_basic): все assert-тесты пройдены.")