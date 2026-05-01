from datetime import datetime
from typing import Any
from typing import Dict
from typing import Optional

from pydantic import Field
from smartprints_core.models import SmartprintsBaseModel

class Option(SmartprintsBaseModel):
    automation_name: Optional[str] = Field(None, alias="automationName")
    created_by: Optional[str] = Field(None, alias="createdBy")
    created_date: Optional[datetime] = Field(None, alias="createdDate")
    description: Optional[str] = None
    description_ar: Optional[str] = None
    family_option_id: Optional[int] = Field(None, alias="familyOptionId")
    family_option_name: Optional[str] = Field(None, alias="familyOptionName")
    family_option_name_ar: Optional[str] = Field(None, alias="familyOptionName_ar")
    family_option_position: Optional[int] = Field(None, alias="familyOptionPosition")
    family_option_status: Optional[str] = Field(None, alias="familyOptionStatus")
    id: Optional[int] = Field(None, alias="idOPTION")
    image_path: Optional[str] = Field(None, alias="imagePath")
    last_import: Optional[datetime] = Field(None, alias="last_import")
    miniature_path: Optional[str] = Field(None, alias="miniaturePath")
    modified_by: Optional[str] = Field(None, alias="modifiedBy")
    modified_date: Optional[datetime] = Field(None, alias="modifiedDate")
    name: Optional[str] = None
    name_ar: Optional[str] = None
    old_id: Optional[int] = Field(None, alias="oldId")
    position: Optional[int] = None
    price: Optional[float] = None
    ref: Optional[str] = None
    status: Optional[str] = None
    tags: Optional[str] = None
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")

class ProductOptionMinified(SmartprintsBaseModel):
    barcode: Optional[str] = None
    extra_price: Optional[float] = Field(None, alias="extraPrice")
    family_option_id: Optional[int] = Field(None, alias="familyOptionId")
    id: Optional[int] = Field(None, alias="idPRODUCT_OPTION")
    modified_date: Optional[datetime] = Field(None, alias="modifiedDate")
    option_id: Optional[int] = Field(None, alias="optionId")
    option_name: Optional[str] = Field(None, alias="optionName")
    position: Optional[int] = None
    preselected: Optional[bool] = None
    price: Optional[float] = None
    product_id: Optional[int] = Field(None, alias="productId")
    product_recipe: Optional[str] = Field(None, alias="productRecipe")
    ref: Optional[str] = None
    status: Optional[str] = None
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")
