"""Configuration for the TibiaData API version supported by this client."""

API_VERSION = 'v5'
API_ROOT = 'https://api.tibiadata.com'


def api_base_url():
    return f'{API_ROOT}/{API_VERSION}'
