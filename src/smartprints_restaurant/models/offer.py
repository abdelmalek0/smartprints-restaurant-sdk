from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import Field
from smartprints_core.models import SmartprintsBaseModel
from .menu import Product, Option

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

class OfferGroup(SmartprintsBaseModel):
    groupe: Optional[Group] = None
    groupe_id: Optional[int] = Field(None, alias="groupeId")
    id: Optional[int] = Field(None, alias="idOFFER_GROUPE")
    offer_id: Optional[int] = Field(None, alias="offerId")
    quantity: Optional[int] = None
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")

class OfferProduct(SmartprintsBaseModel):
    id: Optional[int] = Field(None, alias="idOFFER_PRODUCT")
    offer_id: Optional[int] = Field(None, alias="offerId")
    option: Optional[Option] = None
    option_id: Optional[int] = Field(None, alias="optionId")
    product: Optional[Product] = None
    product_id: Optional[int] = Field(None, alias="productId")
    quantity: Optional[int] = None
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")

class Offer(SmartprintsBaseModel):
    amount: Optional[float] = None
    client_id: Optional[int] = Field(None, alias="clientId")
    client_name: Optional[str] = Field(None, alias="clientName")
    client_name_ar: Optional[str] = Field(None, alias="clientName_ar")
    code: Optional[str] = None
    created_by: Optional[str] = Field(None, alias="createdBy")
    created_date: Optional[datetime] = Field(None, alias="createdDate")
    descripton: Optional[str] = Field(None, alias="descripton")  # Note: API typo
    display: Optional[bool] = None
    end_date: Optional[datetime] = Field(None, alias="end_date")
    final_price: Optional[float] = Field(None, alias="final_price")
    for_all_branches: Optional[bool] = Field(None, alias="forAllBranches")
    for_all_products: Optional[bool] = Field(None, alias="forAllProducts")
    for_kiosk: Optional[bool] = Field(None, alias="forKiosk")
    for_online: Optional[bool] = Field(None, alias="forOnline")
    for_pos: Optional[bool] = Field(None, alias="forPos")
    id: Optional[int] = Field(None, alias="idOFFER")
    image_path: Optional[str] = Field(None, alias="imagePath")
    modified_by: Optional[str] = Field(None, alias="modifiedBy")
    modified_date: Optional[datetime] = Field(None, alias="modifiedDate")
    name: Optional[str] = None
    name_ar: Optional[str] = None
    offer_groupes: Optional[List[OfferGroup]] = Field(None, alias="offerGroupes")
    offer_products: Optional[List[OfferProduct]] = Field(None, alias="offerProducts")
    old_id: Optional[int] = Field(None, alias="oldId")
    position: Optional[int] = None
    pourcentage: Optional[float] = None
    ref: Optional[str] = None
    start_date: Optional[datetime] = Field(None, alias="start_date")
    status: Optional[str] = None
    sum_qty: Optional[int] = Field(None, alias="sumQty")
    time_limited: Optional[bool] = Field(None, alias="timeLimited")
    type: Optional[str] = None
    upselling: Optional[bool] = None
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")

    @property
    def description(self) -> Optional[str]:
        """Alias for the typoed 'descripton' field."""
        return self.descripton

    @description.setter
    def description(self, value: Optional[str]):
        self.descripton = value
