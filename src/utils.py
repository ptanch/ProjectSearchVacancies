from typing import Dict, List


def print_vacancies(vacancies: List[Dict]) -> None:
    """
    Выводит список вакансий в читаемом виде.

    :param vacancies: Список словарей с данными о вакансиях.
    """
    if not vacancies:
        print("Вакансии не найдены.")
        return

    for idx, vac in enumerate(vacancies, start=1):
        name = vac.get("name", "Без названия")
        salary = vac.get("salary", "Не указана")
        url = vac.get("url", "")
        snippet = vac.get("snippet", "Описание отсутствует")
        print(f"{idx}. {name} — {salary} руб.\n   {snippet}\n   {url}\n")


def get_positive_int(prompt: str) -> int:
    """
    Запрашивает у пользователя положительное целое число.

    :param prompt: Текст запроса.
    :return: Введённое положительное целое число.
    """
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Введите положительное число!")
        except ValueError:
            print("Ошибка: введите целое число.")
