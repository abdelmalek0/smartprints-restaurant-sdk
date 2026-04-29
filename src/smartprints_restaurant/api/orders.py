from typing import List, Optional, Dict, Any
from smartprints_core.client import BaseClient
from ..models import Order, OrderLine

class OrdersAPI:
    def __init__(self, client: BaseClient):
        self.client = client

    async def save_order(self, kiosk_id: int, payload: dict) -> Order:
        data = await self.client.post(f"order/save?idKIOSK={kiosk_id}", data=payload)
        return Order.model_validate(data)

    async def check_order_status(self, order_id: int) -> Order:
        data = await self.client.get("order/getById", params={"idORDER": order_id})
        return Order.model_validate(data)

    async def search_orders(self, **params) -> List[Order]:
        data = await self.client.get("order/search/searchOrders", params=params)
        orders = data.get("_embedded", {}).get("order", []) if isinstance(data, dict) else []
        return [Order.model_validate(o) for o in orders]

    async def fetch_orderlines(self, order_id: int) -> List[OrderLine]:
        data = await self.client.get(f"order/{order_id}/orderlines")
        lines = data.get("_embedded", {}).get("orderline", []) if isinstance(data, dict) else data
        return [OrderLine.model_validate(l) for l in lines]

    async def update_order(self, order_id: int, payload: dict) -> Order:
        data = await self.client.patch(f"order/{order_id}", data=payload)
        return Order.model_validate(data)

    async def get_all_orders(self, **params) -> List[Order]:
        data = await self.client.get("order", params=params)
        orders = data.get("_embedded", {}).get("order", []) if isinstance(data, dict) else []
        return [Order.model_validate(o) for o in orders]

    async def get_stats_by_dates_and_branch(self, **params) -> Any:
        return await self.client.get("order/search/getStatsByDatesAndBranch", params=params)

    async def get_stats_by_days_by_branch(self, **params) -> Any:
        return await self.client.get("order/search/getStatsByDaysByBranch", params=params)

    async def fetch_orderline_product(self, orderline_id: int) -> Dict[str, Any]:
        return await self.client.get(f"orderline/{orderline_id}/product")
