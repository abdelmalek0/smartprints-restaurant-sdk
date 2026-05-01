from datetime import datetime
from typing import Any
from typing import Dict
from typing import Optional

from pydantic import Field
from smartprints_core.models import SmartprintsBaseModel

class Userdb(SmartprintsBaseModel):
    id_user: Optional[int] = Field(None, alias="idUSER")
    password: Optional[str] = Field(None, alias="password")
    user_type: Optional[str] = Field(None, alias="type")
    status: Optional[str] = Field(None, alias="status")
    username: Optional[str] = Field(None, alias="username")
    permissions: Optional[str] = Field(None, alias="permissions")
    id_branches: Optional[str] = Field(None, alias="idBRANCHES")
    old_id: Optional[int] = Field(None, alias="oldId")
    client_id: Optional[int] = Field(None, alias="clientId")
    client_name: Optional[str] = Field(None, alias="clientName")
    client_name_ar: Optional[str] = Field(None, alias="clientName_ar")
    branch_name: Optional[str] = Field(None, alias="branchName")
    branch_name_ar: Optional[str] = Field(None, alias="branchName_ar")
    branch_id: Optional[int] = Field(None, alias="branchId")
    kiosk_name: Optional[str] = Field(None, alias="kioskName")
    kiosk_id: Optional[int] = Field(None, alias="kioskId")
    kiosk_type: Optional[str] = Field(None, alias="kioskType")
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")

class Customer(SmartprintsBaseModel):
    created_date: Optional[datetime] = Field(None, alias="createdDate")
    modified_date: Optional[datetime] = Field(None, alias="modifiedDate")
    created_by: Optional[str] = Field(None, alias="createdBy")
    modified_by: Optional[str] = Field(None, alias="modifiedBy")
    id: Optional[int] = Field(None, alias="idCUSTOMER")
    tracking_id: Optional[str] = Field(None, alias="trackingId")
    firebase_token: Optional[str] = Field(None, alias="firebaseToken")
    description: Optional[str] = None
    phone: Optional[str] = None
    payfort_token: Optional[str] = Field(None, alias="payfortToken")
    status: Optional[str] = None
    name: Optional[str] = None
    type: Optional[str] = None
    contact: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    location: Optional[str] = None
    vat: Optional[float] = None
    notes: Optional[str] = None
    old_id: Optional[int] = Field(None, alias="oldId")
    client_id: Optional[int] = Field(None, alias="clientId")
    menu_group_id: Optional[int] = Field(None, alias="menuGroupId")
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")
