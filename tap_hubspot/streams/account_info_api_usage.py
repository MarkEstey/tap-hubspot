from tap_hubspot.client import HubSpotStream
from singer_sdk.typing import *

# Documentation reference: https://developers.hubspot.com/docs/api-reference/latest/account/account-information/get-usage-details
# Required API scopes: oauth

class AccountInfoAPIUsageStream(HubSpotStream):
    name = 'account_info_api_usage'
    path = 'account-info/2026-09/api-usage/daily/private-apps'
    primary_keys = ['name']

    schema = PropertiesList(
        Property('collectedAt', DateTimeType, description="The date and time when the usage data was collected, in ISO 8601 format."),
        Property('currentUsage', IntegerType, description="An integer indicating the current usage count of the API resource."),
        Property('fetchStatus', StringType, description="The status of the data fetch operation. Valid values include 'SUCCESS', 'TIMEOUT', 'FAILURE', 'CACHED', and 'NOTFOUND'."),
        Property('name', StringType, required=True, description="The name of the API resource being tracked."),
        Property('resetsAt', DateTimeType, description="The date and time when the usage limit will reset, in ISO 8601 format."),
        Property('usageLimit', IntegerType, description="An integer representing the maximum allowable usage for the API resource."),
    ).to_dict()
