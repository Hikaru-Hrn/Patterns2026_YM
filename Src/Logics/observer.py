from Src.Core.abstract_observabile import abstract_observabile
from Src.Core.validator import validator
from Src.Dtos.event_dto import event_dto


class observer:
    """Реализация шаблона 'Наблюдатель'."""

    # Список наблюдателей
    handlers: list[abstract_observabile] = []

    @staticmethod
    def add(source: abstract_observabile) -> None:
        """Добавить под наблюдение."""
        validator.validate(source, abstract_observabile)

        for handler in observer.handlers:
            if handler is source:
                return

        observer.handlers.append(source)

    @staticmethod
    def delete(source: abstract_observabile) -> None:
        """Удалить из-под наблюдения."""
        validator.validate(source, abstract_observabile)

        for handler in list(observer.handlers):
            if handler is source:
                observer.handlers.remove(handler)
                return

    @staticmethod
    def create(event_type: str, params: event_dto = None) -> None:
        """Вызвать событие."""
        if params is not None:
            validator.validate(params, event_dto, "params")

        for handler in observer.handlers:
            if handler is not None:
                handler.handler(event_type, params)

    @staticmethod
    def clear() -> None:
        """Очистить список наблюдателей."""
        observer.handlers.clear()
