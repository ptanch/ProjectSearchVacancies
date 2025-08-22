from typing import Any, Dict, List, Optional

from src.abstract_api import HeadHunterAPI
from src.filter import JSONVacancyStorage
from src.hh import Vacancy as HHVacancy
from src.utils import get_positive_int, print_vacancies


def _extract_salary(salary_info: Optional[Dict[str, Any]]) -> int:
    """
    Приводит salary из формата HH (dict с 'from'/'to') к int.
    Берём 'from' если есть, иначе 'to'. При ошибках возвращаем 0.
    """
    if not salary_info or not isinstance(salary_info, dict):
        return 0
    for key in ("from", "to"):
        val = salary_info.get(key)
        if isinstance(val, (int, float)):
            iv = int(val)
            return iv if iv >= 0 else 0
    return 0


def _normalize_items(items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Преобразует элементы ответа HH к единому виду для хранения и печати.
    Использует hh.Vacancy для валидации полей.
    Возвращает список словарей с ключами: name, url, salary, description, snippet.
    """
    normalized: List[Dict[str, Any]] = []
    for it in items:
        name = it.get("name", "")
        url = it.get("alternate_url") or it.get("url") or ""
        salary = _extract_salary(it.get("salary"))

        sn = it.get("snippet") or {}
        snippet_text = " ".join(
            part for part in [sn.get("requirement"), sn.get("responsibility")] if part
        ).strip()

        # Валидируем через hh.Vacancy (она приведёт salary/ссылку, проверит name)
        try:
            v = HHVacancy(name=name, link=url, salary=salary, requirements=snippet_text)
        except Exception:
            continue

        normalized.append({
            "name": v.name,
            "url": v.link,
            "salary": v.salary,
            "description": v.requirements,  # для хранения
            "snippet": v.requirements  # для красивого вывода
        })
    return normalized


def _fetch_from_api(query: str, per_page: int = 50) -> List[Dict[str, Any]]:
    """
    Делает запрос к HH API через твой HeadHunterAPI и нормализует элементы.
    ВАЖНО: передаём валидный area, чтобы не ловить 400 от API.
    """
    api = HeadHunterAPI()
    # area=1 (Москва) по умолчанию, чтобы не отправлять None, вызывающий 400
    items = api.get_vacancies(text=query, area=1, per_page=per_page, page=0)
    return _normalize_items(items)


def user_interface() -> None:
    """
    Консольный интерфейс:
    1) Поиск вакансий по запросу (с последующим сохранением в data/vacancies.json)
    2) Показать топ N вакансий по зарплате
    3) Поиск вакансий по ключевому слову в описании
    4) Удалить все вакансии
    5) Выход
    """
    storage = JSONVacancyStorage()

    while True:
        print("\n=== Меню ===")
        print("1. Поиск вакансий по запросу (HH) и сохранение в файл")
        print("2. Показать топ N вакансий по зарплате (из файла)")
        print("3. Показать вакансии с ключевым словом в описании (из файла)")
        print("4. Удалить все вакансии из файла")
        print("5. Выход")

        choice = input("Выберите действие: ").strip()

        if choice == "1":
            query = input("Введите поисковый запрос: ").strip()
            if not query:
                print("Запрос пустой. Повторите ввод.")
                continue
            try:
                records = _fetch_from_api(query)
            except Exception as e:
                print(f"Ошибка при обращении к API: {e}")
                continue

            before = len(storage.get_vacancies())
            storage.add_vacancies(records)
            after = len(storage.get_vacancies())
            added = max(0, after - before)

            print(f"Найдено {len(records)} вакансий. В файл добавлено: {added} (без дублей).")

        elif choice == "2":
            n = get_positive_int("Введите N (сколько показать): ")
            all_vacs = storage.get_vacancies()
            top = sorted(all_vacs, key=lambda v: v.get("salary", 0), reverse=True)[:n]
            print_vacancies(top)

        elif choice == "3":
            keyword = input("Введите ключевое слово: ").strip().lower()
            if not keyword:
                print("Ключевое слово пустое. Повторите ввод.")
                continue

            all_vacs = storage.get_vacancies()
            filtered = [
                v for v in all_vacs
                if keyword in str(v.get("description", "")).lower()
                   or keyword in str(v.get("snippet", "")).lower()
            ]
            print_vacancies(filtered)

        elif choice == "4":
            storage.delete_vacancies()
            print("Все вакансии удалены.")

        elif choice == "5":
            print("Выход из программы.")
            break

        else:
            print("Неверный выбор. Попробуйте снова.")


if __name__ == "__main__":
    user_interface()
