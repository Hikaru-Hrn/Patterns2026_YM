from Src.Core.abstract_observabile import abstract_observabile
from Src.Core.event_type import event_type
from Src.Dtos.event_dto import crud_event_dto, event_dto
from Src.Logics.observer import observer
from Src.Logics.storage_manager import storage_manager


class recipe_cleanup_observer(abstract_observabile):
    """Наблюдатель, удаляющий номенклатуру из составов рецептов."""

    def __init__(self) -> None:
        """Подписывает наблюдателя на события приложения."""
        observer.add(self)

    def handler(self, event_type_value: str, params: event_dto = None) -> None:
        """Очищает рецепты при удалении номенклатуры и логирует изменения."""
        if event_type_value != event_type.crud_delete():
            return
        if not isinstance(params, crud_event_dto):
            return
        if params.entity_type not in ("nomenclature", "nomenclatures", "nomenclature_model"):
            return

        for recipe in storage_manager().recipes:
            removed_count = 0
            for row in recipe.rows:
                nomenclature = row.nomenclature
                if nomenclature is None or nomenclature.unique_code != params.unique_code:
                    continue
                if recipe.remove_row(row):
                    removed_count += 1

            if removed_count == 0:
                continue

            event = crud_event_dto.create(
                entity_type="receipt",
                operation="remove_nomenclature_from_recipe",
                unique_code=recipe.unique_code,
                name=recipe.name,
                count=removed_count,
            )
            event.message = f"Удалена номенклатура: {params.name} ({params.unique_code})"
            observer.create(event_type.crud_update(), event)
