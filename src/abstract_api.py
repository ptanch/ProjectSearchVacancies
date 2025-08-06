from abc import ABC, abstractmethod


class ConnectAPI(ABC):
    """Абстрактный метод для подключения к API"""

    @abstractmethod
    def connect(self):
        """Метод подключения к API"""
        pass
