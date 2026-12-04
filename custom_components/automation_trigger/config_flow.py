"""Config flow for the Automation Trigger integration."""

from __future__ import annotations

from typing import Any

import voluptuous as vol

from homeassistant.config_entries import ConfigFlow, ConfigFlowResult, OptionsFlow
from homeassistant.core import callback
from homeassistant.helpers.selector import (
    EntitySelector,
    EntitySelectorConfig,
    SelectSelector,
    SelectSelectorConfig,
    SelectSelectorMode,
    TextSelector,
)

from . import (
    CONF_NAME,
    CONF_OFF_AUTOMATION,
    CONF_ON_AUTOMATION,
    CONF_TYPE,
    DOMAIN,
    TYPE_SWITCH,
    TYPE_TOGGLE,
)

_DATA_SCHEMA = vol.Schema(
    {
        vol.Required(CONF_NAME): TextSelector(),
        vol.Required(CONF_TYPE, default=TYPE_SWITCH): SelectSelector(
            SelectSelectorConfig(
                options=[
                    {"value": TYPE_SWITCH, "label": "On/Off switch"},
                    {"value": TYPE_TOGGLE, "label": "Toggle"},
                ],
                mode=SelectSelectorMode.DROPDOWN,
            )
        ),
        vol.Optional(CONF_ON_AUTOMATION): EntitySelector(
            EntitySelectorConfig(domain="automation")
        ),
        vol.Optional(CONF_OFF_AUTOMATION): EntitySelector(
            EntitySelectorConfig(domain="automation")
        ),
    }
)

_OPTIONS_SCHEMA = vol.Schema(
    {
        vol.Optional(CONF_ON_AUTOMATION): EntitySelector(
            EntitySelectorConfig(domain="automation")
        ),
        vol.Optional(CONF_OFF_AUTOMATION): EntitySelector(
            EntitySelectorConfig(domain="automation")
        ),
    }
)


class AutomationTriggerConfigFlow(ConfigFlow, domain=DOMAIN):
    """Handle adding a new Automation Trigger item."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        if user_input is not None:
            return self.async_create_entry(
                title=user_input[CONF_NAME], data=user_input
            )
        return self.async_show_form(step_id="user", data_schema=_DATA_SCHEMA)

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        return AutomationTriggerOptionsFlow(config_entry)


class AutomationTriggerOptionsFlow(OptionsFlow):
    """Handle changing which automations an item triggers."""

    def __init__(self, config_entry) -> None:
        self.config_entry = config_entry

    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        if user_input is not None:
            return self.async_create_entry(title="", data=user_input)
        schema = self.add_suggested_values_to_schema(
            _OPTIONS_SCHEMA,
            {
                CONF_ON_AUTOMATION: self.config_entry.options.get(
                    CONF_ON_AUTOMATION
                )
                or self.config_entry.data.get(CONF_ON_AUTOMATION),
                CONF_OFF_AUTOMATION: self.config_entry.options.get(
                    CONF_OFF_AUTOMATION
                )
                or self.config_entry.data.get(CONF_OFF_AUTOMATION),
            },
        )
        return self.async_show_form(step_id="init", data_schema=schema)
