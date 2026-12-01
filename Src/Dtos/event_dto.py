from Src.Core.abstract_model import abstract_model
from Src.Core.validator import validator


class event_dto(abstract_model):
    """Базовый DTO для передачи параметров события в шаблоне 'Наблюдатель'."""

    __subsystem: str = ""
    __operation: str = ""
    __message: str = ""

    def __init__(self) -> None:
        super().__init__()
        self.__subsystem = ""
        self.__operation = ""
        self.__message = ""

    @property
    def subsystem(self) -> str:
        """Возвращает название подсистемы."""
        return self.__subsystem

    @subsystem.setter
    def subsystem(self, value: str) -> None:
        """Устанавливает название подсистемы."""
        validator.validate(value, str, "subsystem")
        self.__subsystem = value.strip()

    @property
    def operation(self) -> str:
        """Возвращает название операции."""
        return self.__operation

    @operation.setter
    def operation(self, value: str) -> None:
        """Устанавливает название операции."""
        if value is None:
            self.__operation = ""
            return
        self.__operation = str(value).strip()

    @property
    def message(self) -> str:
        """Возвращает дополнительное сообщение события."""
        return self.__message

    @message.setter
    def message(self, value: str) -> None:
        """Устанавливает дополнительное сообщение события."""
        if value is None:
            self.__message = ""
            return
        self.__message = str(value).strip()

    def _collect_parts(self) -> list[tuple[str, object]]:
        """Формирует список пар (ключ, значение) для текстового представления."""
        parts: list[tuple[str, object]] = []
        if self.__subsystem != "":
            parts.append(("subsystem", self.__subsystem))
        if self.__operation != "":
            parts.append(("operation", self.__operation))
        if self.__message != "":
            parts.append(("message", self.__message))
        return parts

    def format_message(self) -> str:
        """Форматирует свойства DTO в строку для записи в лог."""
        return "; ".join(f"{key}: {value}" for key, value in self._collect_parts())

    def __str__(self) -> str:
        return self.format_message()

    @staticmethod
    def create(subsystem: str = "", operation: str = "", message: str = "") -> "event_dto":
        """Фабричный метод создания базового DTO события."""
        dto = event_dto()
        if subsystem != "":
            dto.subsystem = subsystem
        if operation != "":
            dto.operation = operation
        if message != "":
            dto.message = message
        return dto


class crud_event_dto(event_dto):
    """DTO параметров события CRUD-операций."""

    __entity_type: str = ""
    __unique_code: str = ""
    __name: str = ""
    __reason: str = ""
    __count: int | None = None
    __found: bool | None = None

    def __init__(self) -> None:
        super().__init__()
        self.subsystem = "CRUD"
        self.__entity_type = ""
        self.__unique_code = ""
        self.__name = ""
        self.__reason = ""
        self.__count = None
        self.__found = None

    @property
    def entity_type(self) -> str:
        """Возвращает тип доменной сущности."""
        return self.__entity_type

    @entity_type.setter
    def entity_type(self, value: str) -> None:
        """Устанавливает тип доменной сущности."""
        self.__entity_type = str(value).strip() if value is not None else ""

    @property
    def unique_code(self) -> str:
        """Возвращает уникальный код сущности."""
        return self.__unique_code

    @unique_code.setter
    def unique_code(self, value: str) -> None:
        """Устанавливает уникальный код сущности."""
        self.__unique_code = str(value).strip() if value is not None else ""

    @property
    def name(self) -> str:
        """Возвращает наименование сущности."""
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        """Устанавливает наименование сущности."""
        self.__name = str(value).strip() if value is not None else ""

    @property
    def reason(self) -> str:
        """Возвращает причину ошибки."""
        return self.__reason

    @reason.setter
    def reason(self, value: str) -> None:
        """Устанавливает причину ошибки."""
        self.__reason = str(value).strip() if value is not None else ""

    @property
    def count(self) -> int | None:
        """Возвращает количество элементов коллекции."""
        return self.__count

    @count.setter
    def count(self, value: int | None) -> None:
        """Устанавливает количество элементов коллекции."""
        self.__count = int(value) if value is not None else None

    @property
    def found(self) -> bool | None:
        """Возвращает признак успешного поиска."""
        return self.__found

    @found.setter
    def found(self, value: bool | None) -> None:
        """Устанавливает признак успешного поиска."""
        self.__found = bool(value) if value is not None else None

    def _collect_parts(self) -> list[tuple[str, object]]:
        parts = super()._collect_parts()
        if self.__entity_type != "":
            parts.append(("entity_type", self.__entity_type))
        if self.__unique_code != "":
            parts.append(("unique_code", self.__unique_code))
        if self.__name != "":
            parts.append(("name", self.__name))
        if self.__reason != "":
            parts.append(("reason", self.__reason))
        if self.__count is not None:
            parts.append(("count", self.__count))
        if self.__found is not None:
            parts.append(("found", self.__found))
        return parts

    @staticmethod
    def create(
        entity_type: str = "",
        operation: str = "",
        unique_code: str = "",
        name: str = "",
        reason: str = "",
        count: int | None = None,
        found: bool | None = None,
    ) -> "crud_event_dto":
        """Фабричный метод создания DTO события CRUD."""
        dto = crud_event_dto()
        dto.entity_type = entity_type
        dto.operation = operation
        dto.unique_code = unique_code
        dto.name = name
        dto.reason = reason
        dto.count = count
        dto.found = found
        return dto


class storage_event_dto(event_dto):
    """DTO параметров события складской операции."""

    __warehouse: str = ""
    __nomenclature: str = ""
    __value: float = 0.0

    def __init__(self) -> None:
        super().__init__()
        self.subsystem = "Storage"
        self.__warehouse = ""
        self.__nomenclature = ""
        self.__value = 0.0

    @property
    def warehouse(self) -> str:
        """Возвращает наименование склада."""
        return self.__warehouse

    @warehouse.setter
    def warehouse(self, value: str) -> None:
        """Устанавливает наименование склада."""
        self.__warehouse = str(value).strip() if value is not None else ""

    @property
    def nomenclature(self) -> str:
        """Возвращает наименование номенклатуры."""
        return self.__nomenclature

    @nomenclature.setter
    def nomenclature(self, value: str) -> None:
        """Устанавливает наименование номенклатуры."""
        self.__nomenclature = str(value).strip() if value is not None else ""

    @property
    def value(self) -> float:
        """Возвращает объем складского движения."""
        return self.__value

    @value.setter
    def value(self, val: float) -> None:
        """Устанавливает объем складского движения."""
        self.__value = float(val) if val is not None else 0.0

    def _collect_parts(self) -> list[tuple[str, object]]:
        parts = super()._collect_parts()
        if self.__warehouse != "":
            parts.append(("warehouse", self.__warehouse))
        if self.__nomenclature != "":
            parts.append(("nomenclature", self.__nomenclature))
        parts.append(("value", self.__value))
        return parts

    @staticmethod
    def create(
        operation: str = "",
        warehouse: str = "",
        nomenclature: str = "",
        value: float = 0.0,
    ) -> "storage_event_dto":
        """Фабричный метод создания DTO складского события."""
        dto = storage_event_dto()
        dto.operation = operation
        dto.warehouse = warehouse
        dto.nomenclature = nomenclature
        dto.value = value
        return dto


class web_event_dto(event_dto):
    """DTO параметров события вызова web-метода."""

    __method: str = ""
    __url: str = ""

    def __init__(self) -> None:
        super().__init__()
        self.subsystem = "Web"
        self.__method = ""
        self.__url = ""

    @property
    def method(self) -> str:
        """Возвращает HTTP-метод."""
        return self.__method

    @method.setter
    def method(self, value: str) -> None:
        """Устанавливает HTTP-метод."""
        self.__method = str(value).strip() if value is not None else ""

    @property
    def url(self) -> str:
        """Возвращает URL запроса."""
        return self.__url

    @url.setter
    def url(self, value: str) -> None:
        """Устанавливает URL запроса."""
        self.__url = str(value).strip() if value is not None else ""

    def _collect_parts(self) -> list[tuple[str, object]]:
        parts = super()._collect_parts()
        if self.__method != "":
            parts.append(("method", self.__method))
        if self.__url != "":
            parts.append(("url", self.__url))
        return parts

    @staticmethod
    def create(method: str = "", url: str = "") -> "web_event_dto":
        """Фабричный метод создания DTO события вызова web-метода."""
        dto = web_event_dto()
        dto.method = method
        dto.url = url
        return dto


class settings_event_dto(event_dto):
    """DTO параметров события загрузки или изменения настроек."""

    __file_name: str = ""
    __value: str = ""
    __error: str = ""

    def __init__(self) -> None:
        super().__init__()
        self.subsystem = "Settings"
        self.__file_name = ""
        self.__value = ""
        self.__error = ""

    @property
    def file_name(self) -> str:
        """Возвращает имя файла настроек."""
        return self.__file_name

    @file_name.setter
    def file_name(self, value: str) -> None:
        """Устанавливает имя файла настроек."""
        self.__file_name = str(value).strip() if value is not None else ""

    @property
    def value(self) -> str:
        """Возвращает новое значение параметра настроек."""
        return self.__value

    @value.setter
    def value(self, val: object) -> None:
        """Устанавливает новое значение параметра настроек."""
        self.__value = str(val).strip() if val is not None else ""

    @property
    def error(self) -> str:
        """Возвращает текст ошибки при работе с настройками."""
        return self.__error

    @error.setter
    def error(self, value: str) -> None:
        """Устанавливает текст ошибки при работе с настройками."""
        self.__error = str(value).strip() if value is not None else ""

    def _collect_parts(self) -> list[tuple[str, object]]:
        parts = super()._collect_parts()
        if self.__file_name != "":
            parts.append(("file_name", self.__file_name))
        if self.__value != "":
            parts.append(("value", self.__value))
        if self.__error != "":
            parts.append(("error", self.__error))
        return parts

    @staticmethod
    def create(
        operation: str = "",
        file_name: str = "",
        value: object = None,
        error: str = "",
    ) -> "settings_event_dto":
        """Фабричный метод создания DTO события настроек."""
        dto = settings_event_dto()
        dto.operation = operation
        dto.file_name = file_name
        dto.value = value
        dto.error = error
        return dto
