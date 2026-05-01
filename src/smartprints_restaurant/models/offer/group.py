from datetime import datetime
from typing import Any
from typing import Dict
from typing import List
from typing import Optional

from pydantic import Field
from smartprints_core.models import SmartprintsBaseModel

from ..menu import Option
from ..menu import Product

class GroupProduct(SmartprintsBaseModel):
    created_by: Optional[str] = Field(None, alias="createdBy")
    created_date: Optional[datetime] = Field(None, alias="createdDate")
    groupe_id: Optional[int] = Field(None, alias="groupeId")
    id: Optional[int] = Field(None, alias="idGROUPE_PRODUCT")
    modified_by: Optional[str] = Field(None, alias="modifiedBy")
    modified_date: Optional[datetime] = Field(None, alias="modifiedDate")
    option: Optional[Option] = None
    product: Optional[Product] = None
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")

class Group(SmartprintsBaseModel):
    created_by: Optional[str] = Field(None, alias="createdBy")
    created_date: Optional[datetime] = Field(None, alias="createdDate")
    description: Optional[str] = None
    groupe_products: Optional[List[GroupProduct]] = Field(None, alias="groupeProducts")
    id: Optional[int] = Field(None, alias="idGROUPE")
    modified_by: Optional[str] = Field(None, alias="modifiedBy")
    modified_date: Optional[datetime] = Field(None, alias="modifiedDate")
    name: Optional[str] = None
    name_ar: Optional[str] = None
    old_id: Optional[int] = Field(None, alias="oldId")
    position: Optional[int] = None
    status: Optional[str] = None
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")
