from datetime import datetime
from typing import Any
from typing import Dict
from typing import List
from typing import Optional

from pydantic import Field
from pydantic import model_validator
from smartprints_core.models import SmartprintsBaseModel

class Branch(SmartprintsBaseModel):
    created_date: Optional[datetime] = Field(None, alias="createdDate")
    modified_date: Optional[datetime] = Field(None, alias="modifiedDate")
    created_by: Optional[str] = Field(None, alias="createdBy")
    modified_by: Optional[str] = Field(None, alias="modifiedBy")
    id: Optional[int] = Field(None, alias="idBRANCH")
    address: Optional[str] = None
    city: Optional[str] = None
    location: Optional[str] = None
    name: Optional[str] = None
    name_ar: Optional[str] = None
    phone: Optional[str] = None
    status: Optional[str] = None
    last_import: Optional[datetime] = None
    delivery_fee: Optional[float] = Field(None, alias="deliveryFee")
    has_tables: Optional[bool] = Field(None, alias="hasTables")
    print_from_kitchen: Optional[bool] = Field(None, alias="printFromKitchen")
    has_counter_payment: Optional[bool] = Field(None, alias="hasCounterPayment")
    has_delivery_payment: Optional[bool] = Field(None, alias="hasDeliveryPayment")
    has_integration: Optional[bool] = Field(None, alias="hasIntegration")
    has_drive_thru: Optional[bool] = Field(None, alias="hasDriveThru")
    has_qr_menu: Optional[bool] = Field(None, alias="hasQrMenu")
    has_payfort_payment: Optional[bool] = Field(None, alias="hasPayfortPayment")
    has_delivery: Optional[bool] = Field(None, alias="hasDelivery")
    cancel_order_from_kitchen: Optional[bool] = Field(None, alias="cancelOrderFromKitchen")
    for_b2b_customers_only: Optional[bool] = Field(None, alias="forB2BCustomersOnly")
    delivery_distance: Optional[float] = Field(None, alias="deliveryDistance")
    company_name: Optional[str] = Field(None, alias="companyName")
    company_name_ar: Optional[str] = Field(None, alias="companyName_ar")
    company_address: Optional[str] = Field(None, alias="companyAddress")
    company_vat: Optional[str] = Field(None, alias="companyVat")
    always_open: Optional[bool] = Field(None, alias="alwaysOpen")
    start_time: Optional[str] = Field(None, alias="startTime")
    end_time: Optional[str] = Field(None, alias="endTime")
    old_id: Optional[int] = Field(None, alias="oldId")
    has_automation: Optional[bool] = Field(None, alias="hasAutomation")
    ref: Optional[str] = None
    client_name: Optional[str] = Field(None, alias="clientName")
    client_name_ar: Optional[str] = Field(None, alias="clientName_ar")
    client_id: Optional[int] = Field(None, alias="clientId")
    tables_number: Optional[int] = Field(None, alias="tablesNumber")
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")

class BranchMinimal(SmartprintsBaseModel):
    client_id: Optional[int] = None
    source_branch_id: Optional[int] = None
    id: Optional[int] = None
    name: Optional[str] = None
    name_ar: Optional[str] = None
    location: Optional[str] = None
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")

    @model_validator(mode="before")
    @classmethod
    def from_list(cls, data: Any) -> Any:
        if isinstance(data, list):
            return {
                "client_id": data[0],
                "source_branch_id": data[1],
                "id": data[2],
                "name": data[3],
                "name_ar": data[4],
                "location": data[5] if len(data) > 5 else None
            }
        return data
