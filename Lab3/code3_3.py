# Лабораторная работа 3: кодирование Person в строку и обратно
#
# Человек ссылается на друзей, а друзья - друг на друга, поэтому получается
# граф с циклами. Чтобы циклы не мешали, при кодировании каждому человеку
# даём номер и вместо ссылки на объект пишем этот номер.
# Класс Person взят из примера в задании.

import datetime as dt
import json
from typing import Any


class Person:
    """Человек из примера в задании."""

    def __init__(self, name: str, born_in: dt.datetime) -> None:
        self._name = name
        self._friends: list["Person"] = []
        self._born_in = born_in

    def add_friend(self, friend: "Person") -> None:
        self._friends.append(friend)
        friend._friends.append(self)

    # Способ 2 (ООП, не нарушая инкапсуляцию): кодирование методами класса.
    # Плюсы: снаружи приватные поля не трогаем, весь доступ к ним - внутри класса.
    # Минусы: класс теперь знает про формат JSON (смешаны обязанности), логика
    # почти повторяет способ 1, а при чтении всё равно обходим конструктор
    # через __new__, поэтому объект собирается "по кускам".
    def to_json(self) -> str:
        people: list[Person] = []
        self._collect(people)
        data: list[dict[str, Any]] = []
        for person in people:
            friends: list[int] = []
            for friend in person._friends:
                friends.append(people.index(friend))
            data.append({
                "name": person._name,
                "born_in": person._born_in.isoformat(),
                "friends": friends,
            })
        return json.dumps(data, ensure_ascii=False)

    def _collect(self, people: list["Person"]) -> None:
        # собираем всех людей из графа, индекс в списке - это и есть номер
        if self in people:
            return
        people.append(self)
        for friend in self._friends:
            friend._collect(people)

    @classmethod
    def from_json(cls, text: str) -> "Person":
        data: list[dict[str, Any]] = json.loads(text)
        people: list[Person] = []
        for item in data:
            person = cls.__new__(cls)   # объект без вызова __init__
            person._name = item["name"]
            person._born_in = dt.datetime.fromisoformat(item["born_in"])
            person._friends = []
            people.append(person)
        for i, item in enumerate(data):
            for friend_index in item["friends"]:
                people[i]._friends.append(people[friend_index])
        return people[0]


# Способ 1 (ООП, нарушая инкапсуляцию): кодирование внешними функциями.
# Плюсы: класс Person не меняется, вся логика снаружи.
# Минусы: функции лезут в приватные поля _name/_friends/_born_in, поэтому
# код сломается, если поля переименовать или поменять их устройство.
# Объект создаём через __new__ в обход __init__, формат JSON нигде не описан.

def collect_people(person: Person, people: list[Person]) -> None:
    if person in people:
        return
    people.append(person)
    for friend in person._friends:
        collect_people(friend, people)


def encode_violating(person: Person) -> str:
    people: list[Person] = []
    collect_people(person, people)
    data: list[dict[str, Any]] = []
    for p in people:
        friends: list[int] = []
        for friend in p._friends:
            friends.append(people.index(friend))
        data.append({
            "name": p._name,
            "born_in": p._born_in.isoformat(),
            "friends": friends,
        })
    return json.dumps(data, ensure_ascii=False)


def decode_violating(text: str) -> Person:
    data: list[dict[str, Any]] = json.loads(text)
    people: list[Person] = []
    for item in data:
        person = Person.__new__(Person)   # объект без вызова __init__
        person._name = item["name"]
        person._born_in = dt.datetime.fromisoformat(item["born_in"])
        person._friends = []
        people.append(person)
    for i, item in enumerate(data):
        for friend_index in item["friends"]:
            people[i]._friends.append(people[friend_index])
    return people[0]


# Функциональный стиль: человек - это обычный словарь, а не объект.
# Плюсы: нет классов и приватных полей, инкапсуляцию нарушить негде,
# все операции - отдельные функции над словарями.
# Минусы: структуру словаря никто не проверяет, поля легко перепутать;
# для циклов приходится искать объекты по идентичности (is), потому что
# словари сравниваются по значению, а не по ссылке.

def make_person(name: str, born_in: dt.datetime) -> dict[str, Any]:
    return {"name": name, "born_in": born_in.isoformat(), "friends": []}


def add_friend(p1: dict[str, Any], p2: dict[str, Any]) -> None:
    p1["friends"].append(p2)
    p2["friends"].append(p1)


def collect(person: dict[str, Any], people: list[dict[str, Any]]) -> None:
    for p in people:
        if p is person:
            return
    people.append(person)
    for friend in person["friends"]:
        collect(friend, people)


def find_index(person: dict[str, Any], people: list[dict[str, Any]]) -> int:
    for i in range(len(people)):
        if people[i] is person:
            return i
    return -1


def encode(person: dict[str, Any]) -> str:
    people: list[dict[str, Any]] = []
    collect(person, people)
    data: list[dict[str, Any]] = []
    for p in people:
        friends: list[int] = []
        for friend in p["friends"]:
            friends.append(find_index(friend, people))
        data.append({
            "name": p["name"],
            "born_in": p["born_in"],
            "friends": friends,
        })
    return json.dumps(data, ensure_ascii=False)


def decode(text: str) -> dict[str, Any]:
    data: list[dict[str, Any]] = json.loads(text)
    people: list[dict[str, Any]] = []
    for item in data:
        people.append({
            "name": item["name"],
            "born_in": item["born_in"],
            "friends": [],
        })
    for i, item in enumerate(data):
        for friend_index in item["friends"]:
            people[i]["friends"].append(people[friend_index])
    return people[0]


if __name__ == "__main__":
    p1: Person = Person("Ivan", dt.datetime(2020, 4, 12))
    p2: Person = Person("Petr", dt.datetime(2021, 9, 27))
    p1.add_friend(p2)   # теперь p1 и p2 ссылаются друг на друга - цикл

    # способ 1
    text: str = encode_violating(p1)
    with open("person_1.json", "w", encoding="utf-8") as file:
        file.write(text)
    with open("person_1.json", encoding="utf-8") as file:
        text = file.read()
    person1: Person = decode_violating(text)
    print("Способ 1, имя:", person1._name)
    print("Способ 1, друзья:", [friend._name for friend in person1._friends])
    print("Способ 1, друг друга:", [friend._name for friend in person1._friends[0]._friends])

    # способ 2
    text2: str = p1.to_json()
    with open("person_2.json", "w", encoding="utf-8") as file:
        file.write(text2)
    with open("person_2.json", encoding="utf-8") as file:
        text2 = file.read()
    person2: Person = Person.from_json(text2)
    print("Способ 2, json после чтения:", person2.to_json())

    # функциональный стиль
    q1: dict[str, Any] = make_person("Ivan", dt.datetime(2020, 4, 12))
    q2: dict[str, Any] = make_person("Petr", dt.datetime(2021, 9, 27))
    add_friend(q1, q2)
    text3: str = encode(q1)
    with open("person_3.json", "w", encoding="utf-8") as file:
        file.write(text3)
    with open("person_3.json", encoding="utf-8") as file:
        text3 = file.read()
    person3: dict[str, Any] = decode(text3)
    print("ФП, имя:", person3["name"])
    print("ФП, друзья:", [friend["name"] for friend in person3["friends"]])
    print("ФП, друг друга:", [friend["name"] for friend in person3["friends"][0]["friends"]])
