from datetime import datetime
from typing import Any
from typing import Dict
from typing import Optional

from pydantic import Field
from smartprints_core.models import SmartprintsBaseModel

class PaymentMethod(SmartprintsBaseModel):
    created_date: Optional[datetime] = Field(None, alias="createdDate")
    modified_date: Optional[datetime] = Field(None, alias="modifiedDate")
    created_by: Optional[str] = Field(None, alias="createdBy")
    modified_by: Optional[str] = Field(None, alias="modifiedBy")
    id: Optional[int] = Field(None, alias="idPAYMENT_METHOD")
    name: Optional[str] = None
    status: Optional[str] = None
    type: Optional[str] = None
    old_id: Optional[int] = Field(None, alias="oldId")
    client_id: Optional[int] = Field(None, alias="clientId")
    client_name: Optional[str] = Field(None, alias="clientName")
    client_name_ar: Optional[str] = Field(None, alias="clientName_ar")
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")

class Payment(SmartprintsBaseModel):
    amount: Optional[float] = None
    expiry_date: Optional[str] = Field(None, alias="expiryDate")
    id: Optional[int] = Field(None, alias="idPAYMENT")
    payment_method: Optional[PaymentMethod] = Field(None, alias="paymentMethod")
    payment_method_name: Optional[str] = Field(None, alias="paymentMethodName")
    ref: Optional[str] = None
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")
