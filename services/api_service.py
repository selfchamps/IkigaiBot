import logging
from contextlib import closing

import requests

from config import API_URL, API_TOKEN


class ApiClient:
    def __init__(self, base_url: str, token: int) -> None:
        self.base_url = base_url
        self.token = token

    def _request(self, method: str, endpoint: str, params: dict | None = None, data: dict | None = None) -> dict | bool:
        url = f"{self.base_url}/{endpoint}/"
        token = self.token
        with closing(requests.Session()) as session:
            try:
                response = session.request(method=method, url=url, params=params, json=data,
                                           headers={'Content-Type': 'application/json',
                                                    'Authorization': f'Token {token}'})
            except requests.ConnectionError as e:
                logging.error(f"URL address: {url}, ConnectionError: {e}")
                return False
            if response.status_code == 200 or response.status_code == 201:
                return response.json()
            else:
                logging.warning(f"Data retrieval error {response.status_code}. Headers {response.headers}")
                return False

    def get(self, endpoint: str, params: dict | None = None) -> dict | bool:
        return self._request(method='GET', endpoint=endpoint, params=params)

    def post(self, endpoint: str, data: dict) -> dict | bool:
        return self._request(method='POST', endpoint=endpoint, data=data)

    def patch(self, endpoint: str, data: dict, params: dict | None = None) -> dict | bool:
        """
        @param endpoint: /user_data/{user_id}
        @param data: dict
        @param params: dict | None
        @return: dict | bool
        """
        return self._request(method='PATCH', endpoint=endpoint, data=data, params=params)


api = ApiClient(API_URL, API_TOKEN)
