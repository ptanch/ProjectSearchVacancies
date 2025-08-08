import pytest

from src.hh import Vacancy


def test_validate_name_ok():
    v = Vacancy("Python Dev", "https://hh.ru/v1", 100000, "Django")
    assert v.name == "Python Dev"


def test_validate_name_empty():
    with pytest.raises(ValueError):
        Vacancy("", "https://hh.ru/v1", 100000, "Django")


def test_validate_name_not_string():
    with pytest.raises(ValueError):
        Vacancy(123, "https://hh.ru/v1", 100000, "Django")


@pytest.mark.parametrize("link", [
    "http://hh.ru/job1",
    "https://hh.ru/job1"
])
def test_validate_link_ok(link):
    v = Vacancy("Python Dev", link, 100000, "Django")
    assert v.link == link


@pytest.mark.parametrize("link", [
    "", "   ", None, "ftp://hh.ru/job1", "hh.ru/job1"
])
def test_validate_link_invalid(link):
    v = Vacancy("Python Dev", link, 100000, "Django")
    assert v.link == "Ссылка не указана"


@pytest.mark.parametrize("salary, expected", [
    (100000, 100000),               # int
    (100000.0, 100000),             # float
    (-50000, 0),                    # отрицательная
    ("120000 руб", 120000),         # строка с числами
    ("", 0),                        # пустая строка
    (None, 0),                      # None
    ({"from": 150000}, 150000),     # словарь с from
    ({"to": 90000}, 90000),         # словарь с to
    ({"from": "abc"}, 0),           # словарь с некорректным from
    ({"other": 123}, 0),            # словарь без from/to
])
def test_validate_salary(salary, expected):
    v = Vacancy("Python Dev", "https://hh.ru/job1", salary, "Django")
    assert v.salary == expected


def test_validate_requirements_ok():
    v = Vacancy("Python Dev", "https://hh.ru/job1", 100000, "Django experience")
    assert v.requirements == "Django experience"


@pytest.mark.parametrize("req", ["", "   ", None])
def test_validate_requirements_invalid(req):
    v = Vacancy("Python Dev", "https://hh.ru/job1", 100000, req)
    assert v.requirements == "Требования не указаны"


def test_eq_and_lt():
    v1 = Vacancy("A", "https://hh.ru/1", 100000, "Req")
    v2 = Vacancy("B", "https://hh.ru/2", 150000, "Req")
    v3 = Vacancy("C", "https://hh.ru/3", 100000, "Req")

    assert v1 < v2
    assert v2 > v1
    assert v1 == v3
    assert not (v1 != v3)


def test_repr():
    v = Vacancy("Python Dev", "https://hh.ru/job1", 120000, "Django")
    result = repr(v)
    assert "Vacancy(name='Python Dev', salary=120000, link='https://hh.ru/job1')" == result
