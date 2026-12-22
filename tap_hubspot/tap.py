from singer_sdk import Tap
from singer_sdk.typing import *
from tap_hubspot.streams import *

class TapHubSpot(Tap):
    name = 'tap-hubspot'

    config_jsonschema = PropertiesList(
        Property('url_base', StringType, default='https://api.hubapi.com/', description='Base url for the HubSpot API'),
        Property('oauth_client_id', StringType, description='Client ID for OAuth app authentication'),
        Property('oauth_client_secret', StringType, secret=True, description='Client secret for OAuth app authentication'),
        Property('oauth_refresh_token', StringType, secret=True, description='Refresh token for OAuth app authentication'),
        Property('oauth_redirect_uri', StringType, secret=True, description='Redirect URI for OAuth app authentication'),
        Property('service_key', StringType, secret=True, description='Service key authentication'),
        Property('start_date', DateTimeType, default='2006-06-01T00:00:00Z', description='The earliest record date to sync'),
        Property(
            'stream_type_conformance',
            StringType,
            allowed_values=['none', 'root_only', 'recursive'],
            default='root_only',
            description='The level of type conformance to apply to streams '
                '(see: https://sdk.meltano.com/en/latest/classes/singer_sdk.Stream.html#singer_sdk.Stream.TYPE_CONFORMANCE_LEVEL). '
                'Defaults to root_only. Must be one of: none, root_only, recursive',
        ),
        Property('stream_maps', ObjectType(), description='Inline stream maps (see: https://sdk.meltano.com/en/latest/stream_maps.html)'),
        Property('stream_map_config', ObjectType(), description='Inline stream maps config (see: https://sdk.meltano.com/en/latest/stream_maps.html)'),
    ).to_dict()

    def discover_streams(self):
        return [
            AccountInfoAPIUsageStream(self),
            AccountInfoAuditLogsStream(self),
            AccountInfoDetailsStream(self),
            MarketingCampaignsStream(self),
            MarketingEmailsStream(self),
            MarketingEventsStream(self),
        ]

if __name__ == '__main__':
    TapHubSpot.cli()
