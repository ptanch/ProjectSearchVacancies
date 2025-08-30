import pytest

from src.abstract_api import HeadHunterAPI
from src.filter import JSONVacancyStorage, Vacancy


@pytest.fixture
def hh_api():
    return HeadHunterAPI()


@pytest.fixture
def storage(tmp_path):
    """Создаёт тестовое хранилище в temp-папке"""
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    file_path = data_dir / "vacancies.json"

    storage = JSONVacancyStorage(filename="vacancies.json")
    # переопределяем путь на временный
    storage._JSONVacancyStorage__filepath = file_path
    return storage


@pytest.fixture
def sample_vacancies():
    """Возвращает список тестовых вакансий"""
    return [
        Vacancy("Python Dev", "url1", 100000, "Backend developer").to_dict(),
        Vacancy("JS Dev", "url2", 120000, "Frontend developer").to_dict(),
        Vacancy("Data Scientist", "url3", 150000, "ML developer").to_dict()
    ]
