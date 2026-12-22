from tap_hubspot.client import HubSpotStream
from singer_sdk.typing import *

# Documentation reference: https://developers.hubspot.com/docs/api-reference/latest/marketing/marketing-events/get-marketing-events
# Required API scopes: crm.objects.marketing_events.read

class MarketingEventsStream(HubSpotStream):
    name = 'marketing_events'
    path = 'marketing/marketing-events/2026-09'
    primary_keys = ['objectId']
    replication_key = 'updatedAt'
    sorted = True

    schema = PropertiesList(
        Property('appInfo', ObjectType(
            Property('id', StringType, description="The ID of the application"),
            Property('name', StringType, description="The name of the application"),
        )),
        Property('attendees', IntegerType, description="Number of attended contact records of a marketing event"),
        Property('cancellations', IntegerType, description="Number of cancelled contact records of a marketing event"),
        Property('createdAt', DateTimeType, description="The creation date and time of the marketing event"),
        Property('customProperties', ArrayType(ObjectType(
            Property('name', StringType, description="The name of the property in the CRM"),
            Property('value', StringType, description="The value of the property in the CRM"),
        )), description="An array of custom properties associated with the event."),
        Property('endDateTime', DateTimeType, description="The end date and time of the marketing event"),
        Property('eventCancelled', BooleanType, description="Indicates if the marketing event has been cancelled"),
        Property('eventCompleted', BooleanType, description="Indicates if the marketing event has been completed"),
        Property('eventDescription', StringType, description="The description of the marketing event"),
        Property('eventName', StringType, description="The name of the marketing event"),
        Property('eventOrganizer', StringType, description="The name of the organizer of the marketing event"),
        Property('eventStatus', StringType, description="The status of the marketing event"),
        Property('eventStatusV2', StringType, description="The version 2 status of the event, represented as a string."),
        Property('eventType', StringType, description="The type of the marketing event"),
        Property('eventUrl', StringType, description="A URL in the external event application where the marketing event can be managed"),
        Property('externalEventId', StringType, description="The ID that is associated with this marketing event in the external event application"),
        Property('noShows', IntegerType, description="Number of no-show contact records of a marketing event"),
        Property('objectId', StringType, required=True, description="The internal ID of the marketing event in HubSpot"),
        Property('registrants', IntegerType, description="Number of registered contact records of a marketing event"),
        Property('startDateTime', DateTimeType, description="The start date and time of the marketing event"),
        Property('updatedAt', DateTimeType, required=True, description="The update date and time of the marketing event"),
    ).to_dict()
