from abc import ABC, abstractmethod

from Src.Dtos.event_dto import event_dto


class abstract_observabile(ABC):
    """Элемент наблюдения."""

    @abstractmethod
    def handler(self, event_type: str, params: event_dto = None) -> None:
        """Выполнить обработку события."""
        pass
