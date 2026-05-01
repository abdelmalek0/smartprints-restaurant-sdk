from datetime import datetime
from typing import Any
from typing import Dict
from typing import Optional

from pydantic import Field
from smartprints_core.models import SmartprintsBaseModel

class Client(SmartprintsBaseModel):
    created_date: Optional[datetime] = Field(None, alias="createdDate")
    modified_date: Optional[datetime] = Field(None, alias="modifiedDate")
    created_by: Optional[str] = Field(None, alias="createdBy")
    modified_by: Optional[str] = Field(None, alias="modifiedBy")
    id: Optional[int] = Field(None, alias="idCLIENT")
    theme: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None
    contact: Optional[str] = None
    contact_phone: Optional[str] = Field(None, alias="contactPhone")
    description: Optional[str] = None
    email: Optional[str] = None
    fax: Optional[str] = None
    image_path: Optional[str] = Field(None, alias="imagePath")
    dine_in_icon_path: Optional[str] = Field(None, alias="dineInIconPath")
    take_away_icon_path: Optional[str] = Field(None, alias="takeAwayIconPath")
    offer_icon_path: Optional[str] = Field(None, alias="offerIconPath")
    background_path: Optional[str] = Field(None, alias="backgroundPath")
    ticket_header_path: Optional[str] = Field(None, alias="ticketHeaderPath")
    ticket_footer_path: Optional[str] = Field(None, alias="ticketFooterPath")
    mobile: Optional[str] = None
    name: Optional[str] = None
    name_ar: Optional[str] = None
    phone: Optional[str] = None
    site: Optional[str] = None
    status: Optional[str] = None
    vat: Optional[float] = None
    facebook: Optional[str] = None
    twitter: Optional[str] = None
    instagram: Optional[str] = None
    youtube: Optional[str] = None
    tiktok: Optional[str] = None
    snapchat: Optional[str] = None
    has_integration: Optional[bool] = Field(None, alias="hasIntegration")
    integration_type: Optional[str] = Field(None, alias="integrationType")
    menu_brand: Optional[str] = Field(None, alias="menuBrand")
    menu_brand_ar: Optional[str] = Field(None, alias="menuBrand_ar")
    menu_logo_path: Optional[str] = Field(None, alias="menuLogoPath")
    menu_theme: Optional[str] = Field(None, alias="menuTheme")
    menu_dark_mode: Optional[bool] = Field(None, alias="menuDarkMode")
    menu_pwa_name: Optional[str] = Field(None, alias="menuPwaName")
    menu_splash_screen_path: Optional[str] = Field(None, alias="menuSplashScreenPath")
    menu_icon_path: Optional[str] = Field(None, alias="menuIconPath")
    menu_activate_kitchen: Optional[bool] = Field(None, alias="menuActivateKitchen")
    menu_link: Optional[str] = Field(None, alias="menuLink")
    activate_smart_menu: Optional[bool] = Field(None, alias="activateSmartMenu")
    terms_and_conditions: Optional[str] = Field(None, alias="termsAndConditions")
    terms_and_conditions_ar: Optional[str] = Field(None, alias="termsAndConditions_ar")
    payment_type: Optional[str] = Field(None, alias="paymentType")
    menu_extra_script: Optional[str] = Field(None, alias="menuExtraScript")
    old_id: Optional[int] = Field(None, alias="oldId")
    free_edition: Optional[bool] = Field(None, alias="freeEdition")
    uuid: Optional[str] = None
    aggregator_integration_type: Optional[str] = Field(None, alias="aggregatorIntegrationType")
    crn_number: Optional[str] = Field(None, alias="crnNumber")
    street: Optional[str] = None
    building_number: Optional[str] = Field(None, alias="buildingNumber")
    plot_identification: Optional[str] = Field(None, alias="plotIdentification")
    city_subdivision_name: Optional[str] = Field(None, alias="citySubdivisionName")
    city_name: Optional[str] = Field(None, alias="cityName")
    postal_zone: Optional[str] = Field(None, alias="postalZone")
    party_legal_entity_registration_name: Optional[str] = Field(None, alias="partyLegalEntityRegistrationName")
    activate_zatca: Optional[bool] = Field(None, alias="activateZatca")
    links: Optional[Dict[str, Any]] = Field(None, alias="_links")
