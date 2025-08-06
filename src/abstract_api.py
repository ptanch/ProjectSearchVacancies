import time
from abc import ABC, abstractmethod

import httpx


class ConnectAPI(ABC):
    """Абстрактный метод для подключения к API"""

    @abstractmethod
    def _connect(self):
        """Метод подключения к API (определяет базовый URL, заголовки и пр.)"""
        pass

    @abstractmethod
    def get_vacancies(self, **kwargs):
        """Метод для получения вакансий c API"""
        pass


class HeadHunterAPI(ConnectAPI):
    """
    Класс для работы с платформой hh.ru
    Подключается к API и получает вакансии
    """

    def __init__(self):
        self.__base_url = "https://api.hh.ru"
        self.__headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:115.0) "
                "Gecko/20100101 Firefox/115.0"
            ),
            "Accept": "application/json, text/plain, */*",
            "Accept-Language": "ru,en-US;q=0.9,en;q=0.8",
            "Connection": "keep-alive",
            "Referer": "https://hh.ru/",
            "Origin": "https://hh.ru"
        }
        self.__client = httpx.Client(
            headers=self.__headers,
            timeout=10.0,
            follow_redirects=True
        )

    def _connect(self):
        """Проверка доступности API"""

        time.sleep(1)
        response = self.__client.get(f"{self.__base_url}/")
        print("Статус:", response.status_code)
        if response.status_code == 200:
            print("Успешное подключение к API")
        else:
            raise ConnectionError(f"Ошибка подключения: {response.status_code}")

    def get_vacancies(self, text, area=None, per_page=20, page=0):
        """Получение вакансий по ключевому слову и (опционально) региону"""

        self._connect()
        time.sleep(1)
        params = {
            "text": text,
            "area": area,
            "per_page": per_page,
            "page": page
        }

        response = self.__client.get(f"{self.__base_url}/vacancies", params=params)
        if response.status_code == 200:
            return response.json()["items"]
        else:
            raise ValueError(f"Ошибка при получении вакансий: {response.status_code}")


if __name__ == "__main__":
    api = HeadHunterAPI()
    vacancies = api.get_vacancies(text="Python разработчик", area=1)

    for v in vacancies[:5]:
        print(v["name"], "-", v["area"]["name"])
