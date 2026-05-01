from datetime import datetime
from decimal import Decimal
from decimal import ROUND_HALF_UP
from typing import Any
from typing import Dict
from typing import List
from typing import Literal
from typing import Optional

from pydantic import Field
from pydantic import field_validator
from pydantic import model_validator
from smartprints_core.models import SmartprintsBaseModel

from ..enums import OrderStatus

class OrderSearchRequest(SmartprintsBaseModel):
    start: str = Field(description="Start date in HTTP-date string format (e.g., 'Wed, 01 May 2026 00:00:00 GMT')")
    end: str = Field(description="End date in HTTP-date string format (e.g., 'Fri, 30 Apr 2026 23:59:59 GMT')")
    id_client: int = Field(alias="idCLIENT")
    id_branch: int = Field(0, alias="idBRANCH")
    id_kiosk: int = Field(0, alias="idKIOSK")
    id_customer: int = Field(0, alias="idCUSTOMER")
    status: int = 0
    state: int = 0
    source: int = 0
    id_payment_method: int = Field(0, alias="idPAYMENT_METHOD")
    sync: int = 0
    page: int = 0
    size: int = 1_000
    sort: str = "idORDER,desc"

    @field_validator('start', 'end')
    @classmethod
    def validate_http_date(cls, v):
        # Basic check for HTTP-date format (should be improved for production)
        if not isinstance(v, str) or "," not in v or "GMT" not in v:
            raise ValueError("start and end must be HTTP-date strings, e.g., 'Wed, 01 May 2026 00:00:00 GMT'")
        return v

class OrderUpdateRequest(SmartprintsBaseModel):
    id: Optional[int] = Field(None, alias="idORDER")
    date_complete: Optional[datetime] = Field(None, alias="date_complete")
    status: Optional[OrderStatus] = None

class OrderCreateRequest(SmartprintsBaseModel):
    subtotal: str = ""
    vat: str = ""
    total: str
    date: str
    lang: Literal["en", "ar"] = "en"
    payment_ref: str = Field("", alias="payment_ref")
    payment_type: str = Field(..., alias="payment_type")
    takeout: Literal[0, 1] = 1
    ticket_number: str = Field("WhatsApp", alias="ticket_number")
    discount_total: float = Field(0, alias="discountTotal")
    status: OrderStatus
    order_uuid: str = Field(..., alias="order_uuid")
    customer_phone: str = Field(..., alias="customerPhone")
    delivery_location: Optional[str] = Field("", alias="deliveryLocation")
    delivery_fee: Optional[float] = Field(0, alias="deliveryFee")
    orderlines: List[Dict[str, Any]]
    offer_orders: List[Dict[str, Any]] = Field(default_factory=list, alias="offerOrders")
    coupon_orders: List[Dict[str, Any]] = Field(default_factory=list, alias="couponOrders")
    table_number: Optional[str] = Field("", alias="tableNumber")

    @model_validator(mode="after")
    def calculate_taxes(self) -> "OrderCreateRequest":
        try:
            total_decimal = Decimal(self.total)
            tax_rate = Decimal("0.15")
            
            # Subtotal = Total / 1.15
            subtotal_val = total_decimal / (Decimal("1") + tax_rate)
            subtotal_rounded = subtotal_val.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
            
            # VAT = Total - Subtotal (Ensures subtotal + vat == total exactly)
            vat_rounded = total_decimal - subtotal_rounded
            
            if not self.subtotal:
                self.subtotal = f"{subtotal_rounded:.2f}"
            if not self.vat:
                self.vat = f"{vat_rounded:.2f}"
        except (ValueError, TypeError, ArithmeticError):
            pass
        return self
