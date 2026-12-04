"""Button platform — the press control for the "Toggle" type."""

from __future__ import annotations

from homeassistant.components.button import ButtonEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import DOMAIN, AutomationTriggerData


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    data: AutomationTriggerData = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([AutomationTriggerButton(data)])


class AutomationTriggerButton(ButtonEntity):
    """Press to flip the toggle between on and off."""

    _attr_has_entity_name = True

    def __init__(self, data: AutomationTriggerData) -> None:
        self._data = data
        self._attr_unique_id = f"{data.entry.entry_id}_button"
        self._attr_device_info = data.device_info
        self._attr_icon = "mdi:toggle-switch"

    async def async_press(self) -> None:
        await self._data.async_toggle()
