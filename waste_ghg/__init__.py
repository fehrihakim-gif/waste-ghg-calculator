"""Waste-sector GHG calculator: open burning and landfill methane (IPCC 2006)."""

from .composition import read_composition
from .landfill import landfill_emissions, weighted_doc
from .open_burning import open_burning_emissions

__all__ = [
    "read_composition",
    "open_burning_emissions",
    "landfill_emissions",
    "weighted_doc",
]
__version__ = "0.1.0"
