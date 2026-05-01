from datetime import datetime
from typing import Any
from typing import Dict
from typing import Optional

from pydantic import Field
from smartprints_core.models import SmartprintsBaseModel

class Config(SmartprintsBaseModel):
    created_date: Optional[datetime] = Field(None, alias="createdDate")
    modified_date: Optional[datetime] = Field(None, alias="modifiedDate")
    created_by: Optional[str] = Field(None, alias="createdBy")
    modified_by: Optional[str] = Field(None, alias="modifiedBy")
    id: Optional[int] = Field(None, alias="idCONFIG")
    name: Optional[str] = None
    for_all_kiosks: Optional[bool] = Field(None, alias="forAllKiosks")
    for_all_clients: Optional[bool] = Field(None, alias="forAllClients")
    value: Optional[str] = None
    old_id: Optional[int] = Field(None, alias="oldId")
    client_name: Optional[str] = Field(None, alias="clientName")
    client_name_ar: Optional[str] = Field(None, alias="clientName_ar")
    client_id: Optional[int] = Field(None, alias="clientId")
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")
