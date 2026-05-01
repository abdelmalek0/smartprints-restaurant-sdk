from datetime import datetime
from datetime import time
from typing import Any
from typing import Dict
from typing import List
from typing import Optional

from pydantic import Field
from smartprints_core.models import SmartprintsBaseModel

from .family_option import FamilyOptionProduct
from .option import Option

class Product(SmartprintsBaseModel):
    created_date: Optional[datetime] = Field(None, alias="createdDate")
    modified_date: Optional[datetime] = Field(None, alias="modifiedDate")
    created_by: Optional[str] = Field(None, alias="createdBy")
    modified_by: Optional[str] = Field(None, alias="modifiedBy")
    id: Optional[int] = Field(None, alias="idPRODUCT")
    description: Optional[str] = None
    name: Optional[str] = None
    price: Optional[float] = None
    status: Optional[str] = None
    barcode: Optional[str] = None
    name_ar: Optional[str] = None
    description_ar: Optional[str] = None
    position: Optional[int] = None
    tags: Optional[str] = None
    ref: Optional[str] = None
    max_qty: Optional[int] = Field(None, alias="maxQty")
    for_limited_time: Optional[bool] = Field(None, alias="forLimitedTime")
    start_time: Optional[time] = Field(None, alias="startTime")
    end_time: Optional[time] = Field(None, alias="endTime")
    type: Optional[str] = None
    upselling: Optional[bool] = None
    preparable: Optional[bool] = None
    options: Optional[List[Option]] = None
    forecasting_datasource: Optional[str] = Field(None, alias="forecastingDatasource")
    image_path: Optional[str] = Field(None, alias="imagePath")
    miniature_path: Optional[str] = Field(None, alias="miniaturePath")
    liquid: Optional[bool] = None
    sugar: Optional[float] = None
    protein: Optional[float] = None
    allergens: Optional[str] = None
    calories: Optional[float] = None
    salt: Optional[float] = None
    sodium: Optional[float] = None
    cholesterol: Optional[float] = Field(None, alias="cholesterol")
    polyols: Optional[float] = None
    added_sugar: Optional[float] = Field(None, alias="addedSugar")
    dietary_fiber: Optional[float] = Field(None, alias="dietaryFiber")
    trans_fat: Optional[float] = Field(None, alias="transFat")
    saturated_fat: Optional[float] = Field(None, alias="saturatedFat")
    menu_groups_ids: Optional[List[int]] = Field(None, alias="menuGroupsIds")
    display: Optional[bool] = None
    old_id: Optional[int] = Field(None, alias="oldId")
    last_import: Optional[datetime] = Field(None, alias="last_import")
    family_option_products: Optional[List[FamilyOptionProduct]] = Field(None, alias="familyOptionProducts")
    family_option_name: Optional[str] = Field(None, alias="familyOptionName")
    family_option_name_ar: Optional[str] = Field(None, alias="familyOptionName_ar")
    family_option_id: Optional[int] = Field(None, alias="familyOptionId")
    category_name: Optional[str] = Field(None, alias="categoryName")
    category_name_ar: Optional[str] = Field(None, alias="categoryName_ar")
    category_id: Optional[int] = Field(None, alias="categoryId")
    category_position: Optional[int] = Field(None, alias="categoryPosition")
    category_ref_id: Optional[str] = Field(None, alias="categoryRefId")
    ref_image: Optional[str] = Field(None, alias="refImage")
    inventory_item_id: Optional[int] = Field(None, alias="inventoryItemId")
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")
