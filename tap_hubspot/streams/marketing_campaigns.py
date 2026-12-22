from tap_hubspot.client import HubSpotStream
from singer_sdk.typing import *

# Documentation reference: https://developers.hubspot.com/docs/api-reference/latest/marketing/campaigns/get-campaigns
# Required API scopes: marketing.campaigns.read

class MarketingCampaignsStream(HubSpotStream):
    name = 'marketing_campaigns'
    path = 'marketing/campaigns/2026-09'
    primary_keys = ['id']
    replication_key = 'updatedAt'
    sorted = True

    schema = PropertiesList(
        Property('businessUnits', ArrayType(ObjectType(
            Property('id', IntegerType, description="The unique identifier for the business unit, represented as a 64-bit integer."),
        )), description="An array of business units associated with the campaign, where each business unit is represented by its unique identifier."),
        Property('createdAt', DateTimeType, description="The date and time when the campaign was created, in ISO 8601 format."),
        Property('id', StringType, required=True, description="The unique identifier for the campaign."),
        Property('properties', ObjectType(), description="A map of custom property names to their values, representing specific attributes of the campaign."),
        Property('updatedAt', DateTimeType, required=True, description="The date and time when the campaign was last updated, in ISO 8601 format."),
    ).to_dict()
