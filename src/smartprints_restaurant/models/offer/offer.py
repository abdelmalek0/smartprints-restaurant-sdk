from datetime import datetime
from typing import Any
from typing import Dict
from typing import List
from typing import Optional

from pydantic import Field
from smartprints_core.models import SmartprintsBaseModel

from ..menu import Option
from ..menu import Product
from .group import Group

class OfferGroup(SmartprintsBaseModel):
    groupe: Optional[Group] = None
    groupe_id: Optional[int] = Field(None, alias="groupeId")
    id: Optional[int] = Field(None, alias="idOFFER_GROUPE")
    offer_id: Optional[int] = Field(None, alias="offerId")
    quantity: Optional[int] = None
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")

class OfferProduct(SmartprintsBaseModel):
    id: Optional[int] = Field(None, alias="idOFFER_PRODUCT")
    quantity: Optional[int] = None
    product: Optional[Product] = None
    option: Optional[Option] = None
    product_id: Optional[int] = Field(None, alias="productId")
    option_id: Optional[int] = Field(None, alias="optionId")
    offer_id: Optional[int] = Field(None, alias="offerId")
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")

class Offer(SmartprintsBaseModel):
    created_date: Optional[datetime] = Field(None, alias="createdDate")
    modified_date: Optional[datetime] = Field(None, alias="modifiedDate")
    created_by: Optional[str] = Field(None, alias="createdBy")
    modified_by: Optional[str] = Field(None, alias="modifiedBy")
    id: Optional[int] = Field(None, alias="idOFFER")
    name: Optional[str] = None
    type: Optional[str] = None
    name_ar: Optional[str] = None
    code: Optional[str] = None
    descripton: Optional[str] = Field(None, alias="descripton")  # Note: API typo
    display: Optional[bool] = None
    start_date: Optional[datetime] = Field(None, alias="start_date")
    end_date: Optional[datetime] = Field(None, alias="end_date")
    amount: Optional[float] = None
    pourcentage: Optional[float] = None
    final_price: Optional[float] = Field(None, alias="final_price")
    status: Optional[str] = None
    sum_qty: Optional[float] = Field(None, alias="sumQty")
    ref: Optional[str] = None
    position: Optional[int] = None
    upselling: Optional[bool] = None
    for_all_branches: Optional[bool] = Field(None, alias="forAllBranches")
    for_all_products: Optional[bool] = Field(None, alias="forAllProducts")
    time_limited: Optional[bool] = Field(None, alias="timeLimited")
    for_pos: Optional[bool] = Field(None, alias="forPos")
    for_kiosk: Optional[bool] = Field(None, alias="forKiosk")
    for_online: Optional[bool] = Field(None, alias="forOnline")
    image_path: Optional[str] = Field(None, alias="imagePath")
    old_id: Optional[int] = Field(None, alias="oldId")
    offer_products: Optional[List[OfferProduct]] = Field(None, alias="offerProducts")
    offer_groupes: Optional[List[OfferGroup]] = Field(None, alias="offerGroupes")
    client_name: Optional[str] = Field(None, alias="clientName")
    client_name_ar: Optional[str] = Field(None, alias="clientName_ar")
    client_id: Optional[int] = Field(None, alias="clientId")
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")

    @property
    def description(self) -> Optional[str]:
        """Alias for the typoed 'descripton' field."""
        return self.descripton

    @description.setter
    def description(self, value: Optional[str]):
        self.descripton = value
