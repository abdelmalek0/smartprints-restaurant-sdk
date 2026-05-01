from typing import Optional

from smartprints_core.client import BaseClient

from .api.chat import ChatAPI
from .api.discovery import DiscoveryAPI
from .api.menu import MenuAPI
from .api.orders import OrdersAPI
from .api.user import UserAPI

class SmartRestaurantClient(BaseClient):
    """Integrated client for Restaurant POS operations."""

    def _construct_base_url(self, environment: str, version: Optional[str]) -> str:
        prefix = "apidev" if environment == "dev" else "api"
        v = version or "3"
        return f"https://{prefix}{v}.smartprints-ksa.com"

    def __init__(
        self, 
        token: Optional[str] = None, 
        base_url: Optional[str] = None,
        environment: str = "prod",
        version: Optional[str] = "3",
        **kwargs
    ):
        super().__init__(token=token, base_url=base_url, environment=environment, version=version, **kwargs)
        self.discovery = DiscoveryAPI(self)
        self.user = UserAPI(self)
        self.chat = ChatAPI(self)
        self.menu = MenuAPI(self)
        self.orders = OrdersAPI(self)
