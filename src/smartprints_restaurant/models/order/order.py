from datetime import datetime
from typing import Any
from typing import Dict
from typing import Optional

from pydantic import Field
from smartprints_core.models import SmartprintsBaseModel

from ..enums import OrderStatus

class Order(SmartprintsBaseModel):
    created_date: Optional[datetime] = Field(None, alias="createdDate")
    modified_date: Optional[datetime] = Field(None, alias="modifiedDate")
    created_by: Optional[str] = Field(None, alias="createdBy")
    modified_by: Optional[str] = Field(None, alias="modifiedBy")
    id: Optional[int] = Field(None, alias="idORDER")
    vat: Optional[float] = None
    total: Optional[float] = None
    subtotal: Optional[float] = None
    date: Optional[datetime] = None
    business_day: Optional[datetime] = Field(None, alias="businessDay")
    date_complete: Optional[datetime] = Field(None, alias="date_complete")
    date_acceptance: Optional[datetime] = Field(None, alias="date_acceptance")
    date_dispatch: Optional[datetime] = Field(None, alias="date_dispatch")
    date_delivery: Optional[datetime] = Field(None, alias="date_delivery")
    lang: Optional[str] = None
    payment_ref: Optional[str] = Field(None, alias="payment_ref")
    payment_type: Optional[str] = Field(None, alias="payment_type")
    takeout: Optional[int] = None
    sync: Optional[bool] = None
    ticket_number: Optional[str] = Field(None, alias="ticket_number")
    discount_total: Optional[float] = Field(None, alias="discountTotal")
    status: Optional[OrderStatus] = None
    order_uuid: Optional[str] = Field(None, alias="order_uuid")
    delivery_fee: Optional[float] = Field(None, alias="deliveryFee")
    log: Optional[str] = None
    state: Optional[str] = None
    table_number: Optional[str] = Field(None, alias="tableNumber")
    delivery_name: Optional[str] = Field(None, alias="deliveryName")
    delivery_phone: Optional[str] = Field(None, alias="deliveryPhone")
    delivery_notes: Optional[str] = Field(None, alias="deliveryNotes")
    delivery_location: Optional[str] = Field(None, alias="deliveryLocation")
    external_reference: Optional[str] = Field(None, alias="externalReference")
    observation: Optional[str] = None
    xml: Optional[str] = None
    zatca_error: Optional[str] = Field(None, alias="zatcaError")
    payfort_token: Optional[str] = Field(None, alias="payfortToken")
    payment_status: Optional[str] = Field(None, alias="paymentStatus")
    canceled_by: Optional[str] = Field(None, alias="canceledBy")
    customer_phone: Optional[str] = Field(None, alias="customerPhone")
    external_status: Optional[str] = Field(None, alias="externalStatus")
    source: Optional[str] = None
    icv: Optional[str] = None
    ih: Optional[str] = None
    qr: Optional[str] = None
    zatca_status: Optional[str] = Field(None, alias="zatcaStatus")
    xml_refund: Optional[str] = None
    pih_refund: Optional[str] = Field(None, alias="pih_refund")
    icv_refund: Optional[str] = Field(None, alias="icv_refund")
    old_id: Optional[int] = Field(None, alias="oldId")
    client_id: Optional[int] = Field(None, alias="clientId")
    client_name: Optional[str] = Field(None, alias="clientName")
    client_name_ar: Optional[str] = Field(None, alias="clientName_ar")
    branch_name: Optional[str] = Field(None, alias="branchName")
    branch_name_ar: Optional[str] = Field(None, alias="branchName_ar")
    branch_id: Optional[int] = Field(None, alias="branchId")
    kiosk_name: Optional[str] = Field(None, alias="kioskName")
    kiosk_id: Optional[int] = Field(None, alias="kioskId")
    driver_name: Optional[str] = Field(None, alias="driverName")
    driver_id: Optional[int] = Field(None, alias="driverId")
    shift_id: Optional[int] = Field(None, alias="shiftId")
    customer_name: Optional[str] = Field(None, alias="customerName")
    kiosk_type: Optional[str] = Field(None, alias="kioskType")
    duration: Optional[float] = None
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")
