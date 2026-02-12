"""FlexRadioDataUpdateCoordinator for flexradio."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from homeassistant.exceptions import ConfigEntryAuthFailed
from homeassistant.helpers.update_coordinator import (
    FlexRadioDataUpdateCoordinator,
    UpdateFailed,
)

from .api import (
    FlexRadioApiClientAuthenticationError,
    FlexRadioApiClientError,
)

if TYPE_CHECKING:
    from .data import FlexRadioConfigEntry


# https://developers.home-assistant.io/docs/integration_fetching_data#coordinated-single-api-poll-for-data-for-all-entities
class FlexRadioDataUpdateCoordinator(DataUpdateCoordinator):
    """Class to manage fetching data from the API."""

    config_entry: FlexRadioConfigEntry

    async def _async_update_data(self) -> Any:
        """Update data via library."""
        try:
            return await self.config_entry.runtime_data.client.async_get_data()
        except FlexRadioApiClientAuthenticationError as exception:
            raise ConfigEntryAuthFailed(exception) from exception
        except FlexRadioApiClientError as exception:
            raise UpdateFailed(exception) from exception
