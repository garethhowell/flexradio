"""Custom types for flexradio."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from homeassistant.config_entries import ConfigEntry
    from homeassistant.loader import Integration

    from .api import FlexRadioApiClient
    from .coordinator import FlexRadioDataUpdateCoordinator


type FlexRadioConfigEntry = ConfigEntry[FlexRadioData]


@dataclass
class FlexRadioData:
    """Data for the Blueprint integration."""

    client: FlexRadioApiClient
    coordinator: FlexRadioDataUpdateCoordinator
    integration: Integration
