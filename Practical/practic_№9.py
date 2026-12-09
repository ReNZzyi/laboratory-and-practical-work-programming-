# Практическое занятие №9. Основы объектно-ориентированного программирования
# Студент: Петров Данила Максимович
# Группа: ИНБ-б-о-26-2
# Вариант: 14

import itertools
import json
import random
from typing import Any


#* Задача 1 (базовый уровень)
# Сохраните два разных экземпляра Student в один JSON-файл (список объектов
# через to_dict) и загрузите их обратно в виде двух экземпляров.

class Student:
    """Модель студента с поддержкой сериализации в словарь."""

    def __init__(self, name: str, group: str, grades: list[int] | None = None) -> None:
        self.name = name
        self.group = group
        self.grades = list(grades) if grades is not None else []

    def add_grade(self, grade: int) -> None:
        if not (2 <= grade <= 5):
            raise ValueError("Оценка должна быть в диапазоне от 2 до 5.")
        self.grades.append(grade)

    def average(self) -> float:
        return sum(self.grades) / len(self.grades) if self.grades else 0.0

    def to_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "group": self.group,
            "grades": list(self.grades),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Student":
        return cls(
            name=data["name"],
            group=data["group"],
            grades=data.get("grades", []),
        )

    def __str__(self) -> str:
        return f"{self.name} ({self.group}), оценки: {self.grades}, ср. балл: {self.average():.2f}"


#? Задача 2 (средний уровень)
# Реализуйте класс Temperature со свойством celsius (с контролем абсолютного
# нуля) и свойством fahrenheit только для чтения.

class Temperature:
    """Температура с контролем физического предела и вычисляемым Фаренгейтом."""

    ABSOLUTE_ZERO_C = -273.15

    def __init__(self, celsius: float) -> None:
        self._celsius = 0.0
        self.celsius = celsius

    @property
    def celsius(self) -> float:
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        if value < self.ABSOLUTE_ZERO_C:
            raise ValueError(
                f"Температура не может быть ниже абсолютного нуля ({self.ABSOLUTE_ZERO_C} °C)."
            )
        self._celsius = float(value)

    @property
    def fahrenheit(self) -> float:
        return self._celsius * 9 / 5 + 32

    def __str__(self) -> str:
        return f"{self._celsius:.2f} °C ({self.fahrenheit:.2f} °F)"


#! Задача 3 (продвинутый уровень)
# Реализуйте классы Deck и Card: колода создаётся через itertools.product,
# тасуется random.shuffle, метод deal(n) выдаёт карты; смоделируйте раздачу
# на 4 игроков.

class Card:
    """Игральная карта с мастью и номиналом."""

    def __init__(self, rank: str, suit: str) -> None:
        self.rank = rank
        self.suit = suit

    def __str__(self) -> str:
        return f"{self.rank}{self.suit}"

    def __repr__(self) -> str:
        return f"Card({self.rank!r}, {self.suit!r})"


class Deck:
    """Стандартная колода из 52 карт."""

    SUITS = ("♠", "♥", "♦", "♣")
    RANKS = ("2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A")

    def __init__(self) -> None:
        self._cards = [
            Card(rank, suit) for suit, rank in itertools.product(self.SUITS, self.RANKS)
        ]

    def shuffle(self) -> None:
        random.shuffle(self._cards)

    def deal(self, count: int) -> list[Card]:
        if count < 0:
            raise ValueError("Количество карт не может быть отрицательным.")
        if count > len(self._cards):
            raise ValueError(
                f"Недостаточно карт в колоде: запрошено {count}, осталось {len(self._cards)}."
            )
        dealt = self._cards[:count]
        del self._cards[:count]
        return dealt

    def remaining(self) -> int:
        return len(self._cards)


if __name__ == "__main__":
    print("=== Задача 1 (базовый уровень) ===")
    students_file = "pz9_students.json"
    original_students = [
        Student("Петров Данила", "ИНБ-б-о-26-2", [5, 5, 4]),
        Student("Смирнова Анна", "ИНБ-б-о-26-2", [5, 4, 5]),
    ]

    with open(students_file, "w", encoding="utf-8") as f:
        json.dump([s.to_dict() for s in original_students], f, ensure_ascii=False, indent=2)

    with open(students_file, "r", encoding="utf-8") as f:
        raw_list = json.load(f)

    loaded_students = [Student.from_dict(item) for item in raw_list]
    for st in loaded_students:
        print(f"Восстановлен объект ({type(st).__name__}): {st}")

    print("\n=== Задача 2 (средний уровень) ===")
    temp = Temperature(25.0)
    print("Начальная температура:", temp)
    temp.celsius = 100.0
    print("После изменения celsius:", temp)

    try:
        temp.celsius = -300.0
    except ValueError as err:
        print("Перехвачена ошибка абсолютного нуля:", err)

    try:
        temp.fahrenheit = 50.0  # type: ignore[misc]
    except AttributeError as err:
        print("Перехвачена попытка записи в read-only свойство:", err)

    print("\n=== Задача 3 (продвинутый уровень) ===")
    deck = Deck()
    deck.shuffle()
    players = ["Игрок 1", "Игрок 2", "Игрок 3", "Игрок 4"]
    cards_per_player = 5

    for player in players:
        hand = deck.deal(cards_per_player)
        hand_str = ", ".join(str(card) for card in hand)
        print(f"{player}: {hand_str}")
    print("Осталось карт в колоде:", deck.remaining())


# Контрольные вопросы

# 1. В процедурном подходе данные (словари, списки) и функции обработки хранятся
#    раздельно, поэтому любой код может случайно нарушить формат данных. В ООП
#    данные и методы объединяются в объекте: например, в `BankAccount` баланс
#    защищён проверками в `deposit`/`withdraw`, а не лежит открытым полем словаря.

# 2. Класс - это описание структуры и поведения (шаблон, «чертёж»), задающее
#    атрибуты и методы. Объект (экземпляр) - конкретная сущность, созданная по
#    этому классу со своими значениями атрибутов в памяти.

# 3. `__init__` - инициализатор экземпляра, вызываемый при создании объекта;
#    `self` - ссылка на создаваемый (или текущий) экземпляр. Если забыть `self`
#    в объявлении метода, вызов `obj.method()` передаст `obj` первым аргументом
#    и приведёт к `TypeError` из-за несовпадения числа аргументов.

# 4. Атрибут экземпляра принадлежит конкретному объекту (`self.x`), атрибут
#    класса общий для всех экземпляров (`ClassName.x`). При чтении Python сначала
#    ищет атрибут в экземпляре, затем в классе. Присваивание `obj.x = val` создаёт
#    или обновляет атрибут именно у экземпляра `obj`, не меняя атрибут класса.

# 5. Изменяемый атрибут класса (например, `students = []` в теле класса) будет
#    общим для всех экземпляров: добавление элемента в одном экземпляре изменит
#    список у всех остальных. Исправление: создавать новый список внутри `__init__`
#    через `self.students = []`.

# 6. `__str__` задаёт человекочитаемое строковое представление объекта для
#    `print()` и `str()`. `__repr__` ориентирован на разработчика и отладку.
#    Если `__str__` не определён, используется `__repr__`, а по умолчанию выводится
#    строка вида `<__main__.ClassName object at 0x...>`.

# 7. `@property` позволяет обращаться к вычисляемому или контролируемому полю
#    как к обычному атрибуту, сохраняя инкапсуляцию и валидацию в сеттере.
#    Свойство «только для чтения» имеет геттер `@property`, но не определяет
#    сеттер, поэтому попытка присваивания вызывает `AttributeError`.

# 8. Одиночное подчёркивание (`_balance`) в Python - это соглашение, сигнализирующее,
#    что атрибут внутренний и к нему не следует обращаться напрямую снаружи.
#    Технически доступ не запрещён, но следование соглашению поддерживает
#    инкапсуляцию и защищает инварианты класса.

# 9. Метод контейнера (`tasks.find_by_status("done")`) инкапсулирует внутреннее
#    устройство хранилища и гарантирует единый интерфейс работы с объектами,
#    тогда как внешняя функция над списком словарей жёстко привязана к ключам
#    словарей и структуре коллекции.

# 10. `json.dump` умеет сериализовать только базовые типы (`dict`, `list`, `str`,
#     `int`, `float`, `bool`, `None`) и не знает, какие поля пользовательского
#     класса сохранять. Обходные пути: реализовать `to_dict`/`from_dict` или
#     передать пользовательскую функцию в параметр `default` у `json.dump`.

# 11. JSON - текстовый, переносимый и безопасный формат для структурированных
#     данных. `pickle` - двоичный формат только для Python, сохраняющий почти
#     любые объекты, но небезопасный: загрузка недоверенного файла `pickle`
#     способна выполнить произвольный код.

# 12. Цикл «консервации»: при старте `load_state()` читает JSON и собирает
#     экземпляры через `from_dict()`; при выходе `save_state()` преобразует
#     объекты через `to_dict()` и сохраняет в файл. Если файл отсутствует
#     (`FileNotFoundError`) или повреждён (`json.JSONDecodeError`), программа
#     выводит предупреждение и запускается с пустой моделью.

# 13. Сущности выделяют по ключевым понятиям предметной области (существительные:
#     `Warehouse`, `Item`), атрибуты - их характеристики, методы - действия
#     (глаголы). При композиции контейнер (`Warehouse`) хранит экземпляры `Item`
#     и сам отвечает за согласованность коллекции (добавление, списание, поиск).

# 14. Полиморфизм - способность объектов разных классов отвечать на один и тот же
#     интерфейс (`area()`, `perimeter()`) своей реализацией. Код `for s in shapes:
#     total += s.area()` работает для любых подклассов `Shape` без `isinstance`,
#     что позволяет добавлять новые фигуры без изменения обхода.

# 15. Архитектура мини-проекта «учебная ведомость»:
#     - `Student` (ФИО, оценки, `add_grade`, `average`, `to_dict`/`from_dict`);
#     - `Group` (название, список `Student`, поиск и средний балл по группе);
#     - `Journal` (словарь/список групп, сводная статистика, `save`/`load` JSON);
#     - `main()` (консольное меню: загрузка при старте, операции, сохранение при выходе).
#     Проверка выполняется на контрольных тестах: корректные оценки, пустая группа
#     (защита от деления на ноль), оценка вне 2-5 (`ValueError`), битый JSON.
