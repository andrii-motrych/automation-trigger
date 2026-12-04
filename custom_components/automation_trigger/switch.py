"""Switch platform — the "On/Off switch" type."""

from __future__ import annotations

from homeassistant.components.switch import SwitchEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.restore_state import RestoreEntity

from . import DOMAIN, AutomationTriggerData


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    data: AutomationTriggerData = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([AutomationTriggerSwitch(data)])


class AutomationTriggerSwitch(SwitchEntity, RestoreEntity):
    """A virtual on/off switch that triggers automations."""

    _attr_has_entity_name = True

    def __init__(self, data: AutomationTriggerData) -> None:
        self._data = data
        self._attr_unique_id = f"{data.entry.entry_id}_switch"
        self._attr_device_info = data.device_info
        self._attr_icon = "mdi:toggle-switch"

    @property
    def is_on(self) -> bool:
        return self._data.state

    @property
    def extra_state_attributes(self) -> dict:
        return self._data.extra_attributes

    async def async_turn_on(self, **kwargs) -> None:
        await self._data.async_set_state(True)

    async def async_turn_off(self, **kwargs) -> None:
        await self._data.async_set_state(False)

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        last = await self.async_get_last_state()
        if last is not None:
            # Restore previous state without triggering any automation.
            self._data.state = last.state == "on"
        self._data.add_listener(self.async_write_ha_state)

    async def async_will_remove_from_hass(self) -> None:
        self._data.remove_listener(self.async_write_ha_state)
