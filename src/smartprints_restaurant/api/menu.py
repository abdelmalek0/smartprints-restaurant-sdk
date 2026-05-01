from typing import Any
from typing import Dict
from typing import List
from typing import Optional

from smartprints_core.client import BaseClient

from ..models.menu import Category
from ..models.menu import FamilyOption
from ..models.offer import Offer
from ..models.menu import Option
from ..models.menu import Product
from ..models.menu import ProductOptionMinified

class MenuAPI:
    def __init__(self, client: BaseClient):
        self.client = client

    async def fetch_categories(self) -> List[Category]:
        data = await self.client.get("category")
        return [Category.model_validate(c) for c in data.get("_embedded", {}).get("category", [])]

    async def fetch_client_categories(self, client_id: int) -> List[Category]:
        data = await self.client.get(f"client/{client_id}/categories")
        categories = data.get("_embedded", {}).get("category", []) if isinstance(data, dict) else []
        return [Category.model_validate(c) for c in categories]

    async def fetch_products(self, client_id: int) -> List[Product]:
        data = await self.client.get(
            "product/getCustomizedProducts",
            params={"idCUSTOMER": client_id},
        )
        return [Product.model_validate(p) for p in data]

    async def get_prices(self, menu_group_id: int) -> Dict[int, float]:
        data = await self.client.get("product/getPrices", params={"idMENUGROUP": menu_group_id})
        return {item["idPRODUCT"]: item["price"] for item in data}

    async def fetch_product_options(self, product_id: int) -> List[ProductOptionMinified]:
        data = await self.client.get(
            "productoption/getCustomizedProductOptionsMinified",
            params={"idPRODUCT": product_id},
        )
        return [ProductOptionMinified.model_validate(po) for po in data]

    async def fetch_list_options(self) -> List[Option]:
        data = await self.client.get("option")
        options = data.get("_embedded", {}).get("option", []) if isinstance(data, dict) else []
        return [Option.model_validate(o) for o in options]

    async def fetch_option_groups(self) -> List[FamilyOption]:
        data = await self.client.get("familyoption")
        options = data.get("_embedded", {}).get("familyoption", []) if isinstance(data, dict) else []
        return [FamilyOption.model_validate(fo) for fo in options]

    async def fetch_offers(self, client_id: int) -> List[Offer]:
        data = await self.client.get("offer/getActiveOffers", params={"idCLIENT": client_id})
        return [Offer.model_validate(o) for o in data]
