import json
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any, Dict, List


class VacancyStorage(ABC):
    """Абстрактный класс для хранилища вакансий"""

    @abstractmethod
    def add_vacancies(self, vacancies: Dict[str, Any]) -> None:
        """Добавить вакансию в хранилище"""
        pass

    @abstractmethod
    def get_vacancies(self, **criteria) -> List[Dict[str, Any]]:
        """Получить вакансии по критериям"""
        pass

    @abstractmethod
    def delete_vacancies(self, **criteria) -> None:
        """Удалить вакансии по критериям"""
        pass


class JSONVacancyStorage(VacancyStorage):
    """Класс для работы с JSON-файлом"""

    def __init__(self, filename: str = "vacancies.json"):
        project_root = Path(__file__).resolve().parent.parent
        data_dir = project_root / "data"
        data_dir.mkdir(exist_ok=True)  # создаём, если нет
        self.__filepath = data_dir / filename

    def add_vacancies(self, vacancies):
        if isinstance(vacancies, dict):
            vacancies = [vacancies]

        existing_data = []
        if self.__filepath.exists():
            with open(self.__filepath, "r", encoding="utf-8") as f:
                try:
                    existing_data = json.load(f)
                except json.JSONDecodeError:
                    existing_data = []

        existing_ids = {vac["url"] for vac in existing_data}
        new_data = [vac for vac in vacancies if vac["url"] not in existing_ids]

        if new_data:
            existing_data.extend(new_data)
            with open(self.__filepath, "w", encoding="utf-8") as f:
                json.dump(existing_data, f, ensure_ascii=False, indent=4)

    def get_vacancies(self, **criteria):
        if not self.__filepath.exists():
            return []

        with open(self.__filepath, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                return []

        result = data
        for key, value in criteria.items():
            result = [vac for vac in result if vac.get(key) == value]
        return result

    def delete_vacancies(self, **criteria):
        if not self.__filepath.exists():
            return
        with open(self.__filepath, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                data = []

        if not criteria:
            data = []
        else:
            for key, value in criteria.items():
                data = [vac for vac in data if vac.get(key) != value]

        with open(self.__filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)


class Vacancy:
    """Класс для сохранения информации о вакансиях в JSON-файл"""
    def __init__(self, name: str, url: str, salary: int, description: str):
        self.name = name
        self.url = url
        self.salary = salary
        self.description = description

    def to_dict(self) -> Dict[str, Any]:
        """Преобразование в словарь для записи в JSON"""
        return {
            "name": self.name,
            "url": self.url,
            "salary": self.salary,
            "description": self.description
        }


if __name__ == "__main__":
    storage = JSONVacancyStorage()

    vacancies = [
        Vacancy("Python Developer", "https://hh.ru/vacancy/123", 150000, "Опыт работы с Django"),
        Vacancy("Frontend Developer", "https://hh.ru/vacancy/456", 120000, "React, TypeScript")
    ]

    storage = JSONVacancyStorage()

    for v in vacancies:
        storage.add_vacancies(v.to_dict())

    print("Вакансии сохранены в файл:", storage._JSONVacancyStorage__filepath)
