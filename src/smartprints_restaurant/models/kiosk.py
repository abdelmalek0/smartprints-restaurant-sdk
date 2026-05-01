from datetime import datetime
from typing import Any
from typing import Dict
from typing import Optional

from pydantic import Field
from smartprints_core.models import SmartprintsBaseModel

class Kiosk(SmartprintsBaseModel):
    created_date: Optional[datetime] = Field(None, alias="createdDate")
    modified_date: Optional[datetime] = Field(None, alias="modifiedDate")
    created_by: Optional[str] = Field(None, alias="createdBy")
    modified_by: Optional[str] = Field(None, alias="modifiedBy")
    id: Optional[int] = Field(None, alias="idKIOSK")
    description: Optional[str] = None
    ip: Optional[str] = None
    model: Optional[str] = None
    name: Optional[str] = None
    reference: Optional[str] = None
    status: Optional[str] = None
    sleep_mode: Optional[bool] = Field(None, alias="sleepMode")
    pin: Optional[str] = None
    firebase_token: Optional[str] = Field(None, alias="firebaseToken")
    type: Optional[str] = None
    has_automation: Optional[bool] = Field(None, alias="hasAutomation")
    menu_group_modified_date: Optional[datetime] = Field(None, alias="menuGroupModifiedDate")
    pih: Optional[str] = None
    last_icv: Optional[str] = Field(None, alias="lastIcv")
    private_key: Optional[str] = Field(None, alias="privateKey")
    secret: Optional[str] = None
    certificate: Optional[str] = None
    activate_zatca: Optional[bool] = Field(None, alias="activateZatca")
    old_id: Optional[int] = Field(None, alias="oldId")
    client_name: Optional[str] = Field(None, alias="clientName")
    client_name_ar: Optional[str] = Field(None, alias="clientName_ar")
    branch_name: Optional[str] = Field(None, alias="branchName")
    branch_name_ar: Optional[str] = Field(None, alias="branchName_ar")
    client_id: Optional[int] = Field(None, alias="clientId")
    branch_id: Optional[int] = Field(None, alias="branchId")
    menu_group_id: Optional[int] = Field(None, alias="menuGroupId")
    menu_group_id2: Optional[int] = Field(None, alias="menuGroupId2")
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")
