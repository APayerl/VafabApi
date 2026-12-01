#!/bin/env python3

import json
import requests

from .UnofficialTypes import SearchAddressResult, RhServices


class VafabError(Exception):
    """Raised when the Vafab service answers with something unexpected."""


class VafabUnafficial:
    @staticmethod
    def get_address_identifier(address: str) -> SearchAddressResult:
        response = requests.post(
            "https://services.vafabmiljo.se/FutureWebVKFHus/SimpleWastePickup/SearchAdress",
            data=json.dumps({"searchText": address}),
            headers={'Content-type': 'application/json', 'Accept': 'text/plain'}
        )
        return SearchAddressResult.from_dict(response.json())

    @staticmethod
    def get_service_info(address: str) -> RhServices:
        r = requests.get(
            'https://services.vafabmiljo.se/FutureWebVKFHus/SimpleWastePickup/GetWastePickupSchedule',
            params={'address': address}
        )
        return RhServices.from_dict(r.json())

    @staticmethod
    def download_schedule(address: str) -> bytes:
        """Download the pickup schedule for an address as a PDF.

        `address` is an identifier from get_address_identifier(...).buildings.
        The service answers HTTP 200 with an HTML error page when the address
        is not valid, so the content type is checked.
        """
        r = requests.get(
            'https://services.vafabmiljo.se/FutureWebVKFHus/SimpleWastePickup/DownloadWastePickup',
            params={'searchAdress': address}
        )
        r.raise_for_status()
        if 'application/pdf' not in r.headers.get('Content-Type', ''):
            raise VafabError(f"Expected a PDF for address {address!r}, got {r.headers.get('Content-Type')!r}")
        return r.content
