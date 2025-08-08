from unittest.mock import MagicMock, patch

import pytest

from src.abstract_api import HeadHunterAPI


@pytest.fixture
def hh_api():
    return HeadHunterAPI()


def test_connect_success(hh_api, mocker):
    """Проверка успешное подключение к API"""
    mock_get = mocker.patch.object(hh_api._HeadHunterAPI__client, "get", return_value=MagicMock(status_code=200))
    mocker.patch("time.sleep", return_value=None)

    hh_api._connect()

    mock_get.assert_called_once_with("https://api.hh.ru/")


def test_connect_failure(hh_api, mocker):
    """Проверяем, что при ошибке подключения выбрасывается ConnectionError"""
    mock_get = mocker.patch.object(hh_api._HeadHunterAPI__client, "get", return_value=MagicMock(status_code=500))
    mocker.patch("time.sleep", return_value=None)

    with pytest.raises(ConnectionError, match="Ошибка подключения: 500"):
        hh_api._connect()

    mock_get.assert_called_once_with("https://api.hh.ru/")


def test_get_vacancies_success(hh_api, mocker):
    """Проверка успешного получения вакансий"""
    mock_connect = mocker.patch.object(hh_api, "_connect", return_value=None)
    fake_items = [{"name": "Python Dev"}, {"name": "Data Scientist"}]
    mock_get = mocker.patch.object(
        hh_api._HeadHunterAPI__client,
        "get",
        return_value=MagicMock(status_code=200, json=lambda: {"items": fake_items})
    )
    mocker.patch("time.sleep", return_value=None)

    result = hh_api.get_vacancies("python", area=1, per_page=10, page=2)

    mock_connect.assert_called_once()
    mock_get.assert_called_with(
        "https://api.hh.ru/vacancies",
        params={"text": "python", "area": 1, "per_page": 10, "page": 2}
    )
    assert result == fake_items


def test_get_vacancies_failure(hh_api, mocker):
    """Проверка выброса ValueError при ошибке API"""
    mocker.patch.object(hh_api, "_connect", return_value=None)
    mocker.patch("time.sleep", return_value=None)
    mock_get = mocker.patch.object(
        hh_api._HeadHunterAPI__client,
        "get",
        return_value=MagicMock(status_code=404)
    )

    with pytest.raises(ValueError, match="Ошибка при получении вакансий: 404"):
        hh_api.get_vacancies("python")

    mock_get.assert_called_with(
        "https://api.hh.ru/vacancies",
        params={"text": "python", "area": None, "per_page": 20, "page": 0}
    )
