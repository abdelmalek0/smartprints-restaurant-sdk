from datetime import datetime
from typing import Any
from typing import Dict
from typing import List
from typing import Optional

from pydantic import Field
from smartprints_core.models import SmartprintsBaseModel

from ..client import Client

class FamilyOptionProduct(SmartprintsBaseModel):
    created_by: Optional[str] = Field(None, alias="createdBy")
    created_date: Optional[datetime] = Field(None, alias="createdDate")
    family_option_ref: Optional[str] = Field(None, alias="familyOptionRef")
    id: Optional[int] = Field(None, alias="idFAMILY_OPTION_PRODUCT")
    limite: Optional[int] = None
    min: Optional[int] = None
    modified_by: Optional[str] = Field(None, alias="modifiedBy")
    modified_date: Optional[datetime] = Field(None, alias="modifiedDate")
    product_ref: Optional[str] = Field(None, alias="productRef")
    status: Optional[str] = None
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")

class FamilyOption(SmartprintsBaseModel):
    automation_name: Optional[str] = Field(None, alias="automationName")
    client: Optional[Client] = None
    created_by: Optional[str] = Field(None, alias="createdBy")
    created_date: Optional[datetime] = Field(None, alias="createdDate")
    description: Optional[str] = None
    description_ar: Optional[str] = None
    family_option_products: Optional[List[FamilyOptionProduct]] = Field(None, alias="familyOptionProducts")
    id: Optional[int] = Field(None, alias="idFAMILY_OPTION")
    image_path: Optional[str] = Field(None, alias="imagePath")
    last_import: Optional[datetime] = Field(None, alias="last_import")
    limite: Optional[int] = None
    min: Optional[int] = None
    miniature_path: Optional[str] = Field(None, alias="miniaturePath")
    modified_by: Optional[str] = Field(None, alias="modifiedBy")
    modified_date: Optional[datetime] = Field(None, alias="modifiedDate")
    name: Optional[str] = None
    name_ar: Optional[str] = None
    old_id: Optional[int] = Field(None, alias="oldId")
    position: Optional[int] = None
    ref: Optional[str] = None
    status: Optional[str] = None
    type: Optional[str] = None
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")
