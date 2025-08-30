from typing import Dict, List

from src.utils import print_vacancies


def test_print_vacancies_empty(capsys):
    print_vacancies([])
    captured = capsys.readouterr()
    assert "Вакансии не найдены." in captured.out


def test_print_vacancies_with_data(capsys):
    vacancies: List[Dict] = [
        {"name": "Python Developer", "salary": 150000, "url": "https://hh.ru/vac1", "snippet": "Разработка ПО"},
        {"name": "Data Scientist", "salary": 200000, "url": "https://hh.ru/vac2", "snippet": "Анализ данных"},
    ]
    print_vacancies(vacancies)
    captured = capsys.readouterr()
    assert "1. Python Developer — 150000 руб." in captured.out
    assert "2. Data Scientist — 200000 руб." in captured.out
