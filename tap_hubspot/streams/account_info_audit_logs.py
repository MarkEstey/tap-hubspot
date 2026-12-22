from tap_hubspot.client import HubSpotStream
from singer_sdk.typing import *

# Documentation reference: https://developers.hubspot.com/docs/api-reference/latest/account/audit-logs/get-audit-logs
# Required API scopes: account-info.security.read or account.audit_logs.read

class AccountInfoAuditLogsStream(HubSpotStream):
    name = 'account_info_audit_logs'
    path = 'account-info/2026-09/activity/audit-logs'
    primary_keys = ['id']
    replication_key = 'occurredAt'
    sorted = True

    schema = PropertiesList(
        Property('actingUser', ObjectType(
            Property('userEmail', StringType, description="The email address of the user who performed the action."),
            Property('userId', IntegerType, description="The user's unique ID."),
        )),
        Property('action', StringType, description="The type of action taken."),
        Property('category', StringType, description="The category of the activity."),
        Property('id', StringType, required=True, description="The login activity's unique ID."),
        Property('occurredAt', DateTimeType, description="The time that the action occurred at."),
        Property('subCategory', StringType, description="The subcategory of the activity."),
        Property('targetObjectId', StringType, description="The ID of the impacted object."),
    ).to_dict()
