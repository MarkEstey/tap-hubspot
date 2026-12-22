from tap_hubspot.client import HubSpotStream
from singer_sdk.typing import *

# Documentation reference: https://developers.hubspot.com/docs/api-reference/latest/account/account-information/get-account-details
# Required API scopes: oauth

class AccountInfoDetailsStream(HubSpotStream):
    name = 'account_info_details'
    path = 'account-info/2026-09/details'
    records_jsonpath = '$'

    schema = PropertiesList(
        Property('accountType', StringType, description="The type of account associated with the portal. Valid values include 'STANDARD', 'DEVELOPER_TEST', 'SANDBOX', and 'APP_DEVELOPER'."),
        Property('additionalCurrencies', ArrayType(StringType), description="An array of additional currencies supported by the portal, each represented as a string."),
        Property('companyCurrency', StringType, description="The primary currency used by the company, represented as a string."),
        Property('createdAt', IntegerType, description="The timestamp when the portal was created, represented as a Unix timestamp in milliseconds."),
        Property('dataHostingLocation', StringType, description="The location where the portal's data is hosted, represented as a string."),
        Property('portalId', IntegerType, description="The unique identifier for the HubSpot portal, represented as an integer."),
        Property('portalName', StringType, description="The name of the portal, represented as a string."),
        Property('timeZone', StringType, description="The time zone setting of the portal, represented as a string."),
        Property('uiDomain', StringType, description="The domain used for the portal's user interface, represented as a string."),
        Property('utcOffset', StringType, description="The UTC offset of the portal's time zone, represented as a string."),
        Property('utcOffsetMilliseconds', IntegerType, description="The UTC offset of the portal's time zone in milliseconds, represented as an integer."),
    ).to_dict()
