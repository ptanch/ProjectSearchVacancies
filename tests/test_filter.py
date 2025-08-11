import json


def test_add_and_get_vacancies(storage, sample_vacancies):
    # Добавляем вакансии
    storage.add_vacancies(sample_vacancies)

    # Читаем напрямую из файла
    with open(storage._JSONVacancyStorage__filepath, encoding="utf-8") as f:
        data = json.load(f)

    assert len(data) == 3
    assert data[0]["name"] == "Python Dev"

    # Проверка через get_vacancies
    results = storage.get_vacancies(name="Python Dev")
    assert len(results) == 1
    assert results[0]["salary"] == 100000


def test_no_duplicates(storage, sample_vacancies):
    storage.add_vacancies(sample_vacancies)
    storage.add_vacancies([sample_vacancies[0]])

    with open(storage._JSONVacancyStorage__filepath, encoding="utf-8") as f:
        data = json.load(f)

    assert len(data) == 3


def test_delete_by_criteria(storage, sample_vacancies):
    storage.add_vacancies(sample_vacancies)
    storage.delete_vacancies(name="Python Dev")

    results = storage.get_vacancies()
    assert len(results) == 2
    assert all(v["name"] != "Python Dev" for v in results)


def test_delete_all(storage, sample_vacancies):
    storage.add_vacancies(sample_vacancies)
    storage.delete_vacancies()  # удаляем всё

    results = storage.get_vacancies()
    assert results == []
