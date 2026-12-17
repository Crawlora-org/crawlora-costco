"""Typed Costco client for the Crawlora hosted API."""

from .platform import CostcoClient, AsyncCostcoClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = CostcoClient
AsyncClient = AsyncCostcoClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Costco'
PLATFORM = 'costco'
CONTRACT_REVISION = 'sha256:d886d2285769842d9bfc9326f4d135804a0803febc3d14cd1f0b90cbbf2beaa7'

__all__ = [
    "CostcoClient", "AsyncCostcoClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
