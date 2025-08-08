from functools import total_ordering


@total_ordering
class Vacancy:
    """Класс для работы с вакансиями"""
    __slots__ = ("name", "link", "salary", "requirements")

    def __init__(self, name: str, link: str, salary: str, requirements: str):
        self.name = self.__validate_name(name)
        self.link = self.__validate_link(link)
        self.salary = self.__validate_salary(salary)
        self.requirements = self.__validate_requirements(requirements)

    @staticmethod
    def __validate_name(value):
        """Проверка написания названия вакансии"""

        if not isinstance(value, str) or not value.strip():
            raise ValueError("Название вакансии должно быть непустой строкой")
        return value.strip()

    @staticmethod
    def __validate_link(value):
        """Проверяет написание ссылки"""

        if not isinstance(value, str) or not value.strip():
            return "Ссылка не указана"
        value = value.strip()
        if not (value.startswith("http://") or value.startswith("https://")):
            return "Ссылка не указана"
        return value

    @staticmethod
    def __validate_salary(value):
        """
        Возвращает числовую зарплату (int).
        Если значение не указано или не удаётся извлечь данные — возвращает 0.
        """

        if value is None:
            return 0
        if isinstance(value, (int, float)):
            try:
                val = int(value)
                return val if val >= 0 else 0
            except Exception:
                return 0

        if isinstance(value, str):
            s = value.strip()
            if not s:
                return 0
            digits = "".join(ch for ch in s if ch.isdigit())
            return int(digits) if digits else 0

        if isinstance(value, dict):
            if value.get("from"):
                try:
                    return int(value["from"])
                except Exception:
                    return 0
            if value.get("to"):
                try:
                    return int(value["to"])
                except Exception:
                    return 0
            return 0
        return 0

    @staticmethod
    def __validate_requirements(value):
        if not isinstance(value, str) or not value.strip():
            return "Требования не указаны"
        return value.strip()

    def __eq__(self, other):
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.salary == other.salary

    def __lt__(self, other):
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.salary < other.salary

    def __repr__(self):
        return (f"Vacancy(name='{self.name}', salary={self.salary}, "
                f"link='{self.link}')")


if __name__ == "__main__":
    v1 = Vacancy("Python разработчик", "https://hh.ru/vac1", 120000, "Опыт с Django")
    v2 = Vacancy("Data Scientist", "https://hh.ru/vac2", None, "Опыт с ML")

    print(v1)  # Vacancy(Python разработчик, 120000 руб)
    print(v2)  # Vacancy(Data Scientist, 0 руб)

    print(v1 > v2)  # True
    print(v1 == v2)  # False
