from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import Field
from smartprints_core.models import SmartprintsBaseModel
from .client import Client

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

class Product(SmartprintsBaseModel):
    added_sugar: Optional[float] = Field(None, alias="addedSugar")
    allergens: Optional[str] = None
    barcode: Optional[str] = None
    calories: Optional[float] = None
    category: Optional[Category] = None
    category_id: Optional[int] = Field(None, alias="categoryId")
    category_name: Optional[str] = Field(None, alias="categoryName")
    category_name_ar: Optional[str] = Field(None, alias="categoryName_ar")
    category_position: Optional[int] = Field(None, alias="categoryPosition")
    category_ref_id: Optional[str] = Field(None, alias="categoryRefId")
    cholesterol: Optional[float] = Field(None, alias="cholesterol")
    created_by: Optional[str] = Field(None, alias="createdBy")
    created_date: Optional[datetime] = Field(None, alias="createdDate")
    description: Optional[str] = None
    description_ar: Optional[str] = None
    dietary_fiber: Optional[float] = Field(None, alias="dietaryFiber")
    display: Optional[bool] = None
    end_time: Optional[datetime] = Field(None, alias="endTime")
    family_option_id: Optional[int] = Field(None, alias="familyOptionId")
    family_option_name: Optional[str] = Field(None, alias="familyOptionName")
    family_option_name_ar: Optional[str] = Field(None, alias="familyOptionName_ar")
    family_option_products: Optional[List[FamilyOptionProduct]] = Field(None, alias="familyOptionProducts")
    for_limited_time: Optional[bool] = Field(None, alias="forLimitedTime")
    forecasting_datasource: Optional[str] = Field(None, alias="forecastingDatasource")
    id: Optional[int] = Field(None, alias="idPRODUCT")
    image_path: Optional[str] = Field(None, alias="imagePath")
    inventory_item_id: Optional[int] = Field(None, alias="inventoryItemId")
    last_import: Optional[datetime] = Field(None, alias="last_import")
    liquid: Optional[bool] = None
    max_qty: Optional[int] = Field(None, alias="maxQty")
    menu_groups_ids: Optional[List[int]] = Field(None, alias="menuGroupsIds")
    miniature_path: Optional[str] = Field(None, alias="miniaturePath")
    modified_by: Optional[str] = Field(None, alias="modifiedBy")
    modified_date: Optional[datetime] = Field(None, alias="modifiedDate")
    name: Optional[str] = None
    name_ar: Optional[str] = None
    old_id: Optional[int] = Field(None, alias="oldId")
    options: Optional[List[Option]] = None
    polyols: Optional[float] = None
    position: Optional[int] = None
    preparable: Optional[bool] = None
    price: Optional[float] = None
    protein: Optional[float] = None
    ref: Optional[str] = None
    ref_image: Optional[str] = Field(None, alias="refImage")
    salt: Optional[float] = None
    saturated_fat: Optional[float] = Field(None, alias="saturatedFat")
    sodium: Optional[float] = None
    start_time: Optional[datetime] = Field(None, alias="startTime")
    status: Optional[str] = None
    sugar: Optional[float] = None
    tags: Optional[str] = None
    trans_fat: Optional[float] = Field(None, alias="transFat")
    type: Optional[str] = None
    upselling: Optional[bool] = None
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
