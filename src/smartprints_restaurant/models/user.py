from typing import Optional, Dict, Any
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
