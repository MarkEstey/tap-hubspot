from functools import cached_property

from singer_sdk.authenticators import BearerTokenAuthenticator, OAuthAuthenticator
from singer_sdk.helpers.conform import TypeConformanceLevel
from singer_sdk.pagination import JSONPathPaginator
from singer_sdk.streams import RESTStream

# Base API documentation: https://developers.hubspot.com/docs/api-reference/latest/overview

class HubSpotOAuthAuthenticator(OAuthAuthenticator):
    def __init__(self, refresh_token=None, redirect_uri=None, **kwargs):
        super().__init__(**kwargs)
        self.refresh_token = refresh_token
        self.redirect_uri = redirect_uri

    @property
    def oauth_request_body(self):
        return {
            'grant_type': 'refresh_token',
            'client_id': self.client_id,
            'client_secret': self.client_secret,
            'refresh_token': self.refresh_token,
            'redirect_uri': self.redirect_uri
        }

class HubSpotStream(RESTStream):
    records_jsonpath = '$.results[*]'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.TYPE_CONFORMANCE_LEVEL = {
            'none': TypeConformanceLevel.NONE,
            'root_only': TypeConformanceLevel.ROOT_ONLY,
            'recursive': TypeConformanceLevel.RECURSIVE,
        }.get(self.config['stream_type_conformance'])

    @property
    def url_base(self):
        return self.config['url_base']

    @cached_property
    def authenticator(self):
        if 'service_key' in self.config:
            return BearerTokenAuthenticator(token=self.config['service_key'])
        else:
            return HubSpotOAuthAuthenticator(
                auth_endpoint='https://api.hubapi.com/oauth/v3/token',
                client_id=self.config['oauth_client_id'],
                client_secret=self.config['oauth_client_secret'],
                refresh_token=self.config['oauth_refresh_token'],
                redirect_uri=self.config['oauth_redirect_uri']
            )

    def get_new_paginator(self):
        return JSONPathPaginator(jsonpath='$.paging.next.after')

    def get_url_params(self, context, next_page_token):
        params = {'limit': 1000}

        if next_page_token:
            params['after'] = next_page_token

        if self.replication_key == 'updatedAt':
            params['sort'] = 'updatedAt'
            params['updatedAfter'] = self.get_starting_timestamp(context).isoformat()

        if self.replication_key == 'occurredAt':
            params['sort'] = 'occurredAt'
            params['occurredAfter'] = self.get_starting_timestamp(context).isoformat()

        return params
