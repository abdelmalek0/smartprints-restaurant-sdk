from typing import Optional, List, Dict, Any
from pydantic import Field
from smartprints_core.models import SmartprintsBaseModel
from .enums import OrderStatus

class OrderLine(SmartprintsBaseModel):
    id: Optional[int] = Field(None, alias="idORDERLINE")
    product_id: Optional[int] = Field(None, alias="idPRODUCT")
    quantity: Optional[float] = None
    price: Optional[float] = None
    total: Optional[float] = None
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")

class Order(SmartprintsBaseModel):
    id: Optional[int] = Field(None, alias="idORDER")
    status: Optional[OrderStatus] = None
    total: Optional[float] = None
    created_at: Optional[str] = Field(None, alias="date")
    client_id: Optional[int] = Field(None, alias="idCLIENT")
    branch_id: Optional[int] = Field(None, alias="idBRANCH")
    source: Optional[str] = None
    order_lines: Optional[List[OrderLine]] = Field(None, alias="orderLines")
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")
