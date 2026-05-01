from datetime import datetime
from typing import Any
from typing import Dict
from typing import Optional

from pydantic import Field
from smartprints_core.models import SmartprintsBaseModel

class Category(SmartprintsBaseModel):
    created_date: Optional[datetime] = Field(None, alias="createdDate")
    modified_date: Optional[datetime] = Field(None, alias="modifiedDate")
    created_by: Optional[str] = Field(None, alias="createdBy")
    modified_by: Optional[str] = Field(None, alias="modifiedBy")
    id: Optional[int] = Field(None, alias="idCATEGORY")
    description: Optional[str] = None
    image_path: Optional[str] = Field(None, alias="imagePath")
    miniature_path: Optional[str] = Field(None, alias="miniaturePath")
    position: Optional[int] = None
    name: Optional[str] = None
    status: Optional[str] = None
    name_ar: Optional[str] = None
    description_ar: Optional[str] = None
    tags: Optional[str] = None
    ref: Optional[str] = None
    ref_image: Optional[str] = Field(None, alias="refImage")
    old_id: Optional[int] = Field(None, alias="oldId")
    client_name: Optional[str] = Field(None, alias="clientName")
    client_name_ar: Optional[str] = Field(None, alias="clientName_ar")
    client_id: Optional[int] = Field(None, alias="clientId")
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")
