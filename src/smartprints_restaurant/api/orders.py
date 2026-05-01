from typing import Any
from typing import Dict
from typing import List
from typing import Optional

from smartprints_core.client import BaseClient

from ..models.order import Order
from ..models.order import OrderCreateRequest
from ..models.order import OrderLine
from ..models.order import OrderSearchRequest
from ..models.order import OrderUpdateRequest
from ..models.menu import Product

class OrdersAPI:
    def __init__(self, client: BaseClient):
        self.client = client

    async def save_order(self, kiosk_id: int, payload: OrderCreateRequest) -> Order:
        data = await self.client.post(
            f"order/save?idKIOSK={kiosk_id}", 
            data=payload.model_dump(by_alias=True, exclude_none=True)
        )
        return Order.model_validate(data)

    async def check_order_status(self, order_id: int) -> Order:
        data = await self.client.get("order/getById", params={"idORDER": order_id})
        return Order.model_validate(data)

    async def search_orders(self, params: OrderSearchRequest) -> List[Order]:
        data = await self.client.get(
            "order/search/searchOrders", 
            params=params.model_dump(by_alias=True, exclude_none=True)
        )
        orders = data.get("_embedded", {}).get("order", []) if isinstance(data, dict) else []
        return [Order.model_validate(o) for o in orders]

    async def fetch_orderlines(self, order_id: int) -> List[OrderLine]:
        data = await self.client.get(f"order/{order_id}/orderlines")
        lines = data.get("_embedded", {}).get("orderline", []) if isinstance(data, dict) else data
        return [OrderLine.model_validate(l) for l in lines]

    async def update_order(self, order_id: int, payload: OrderUpdateRequest) -> Order:
        data = await self.client.patch(
            f"order/{order_id}", 
            data=payload.model_dump(by_alias=True, exclude_none=True)
        )
        return Order.model_validate(data)

    async def fetch_orderline_product(self, orderline_id: int) -> Product:
        data = await self.client.get(f"orderline/{orderline_id}/product")
        return Product.model_validate(data)
