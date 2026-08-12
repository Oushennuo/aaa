import requests
import json
import logging
from config.settings import TIMEOUT

logger = logging.getLogger(__name__)


class HttpClient:

    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()
        self.token = None

    def set_token(self, token):
        self.token = token
        self.session.headers.update({"Authorization": f"Bearer {token}"})

    def get(self, path, **kwargs):
        url = f"{self.base_url}{path}"
        logger.info(f"GET request: {url}, params: {kwargs.get('params', '')}")
        try:
            response = self.session.get(url, timeout=TIMEOUT, **kwargs)
            logger.info(f"GET response: status={response.status_code}, body={response.text[:200]}")
            return response
        except Exception as e:
            logger.error(f"GET request failed: {e}")
            raise

    def post(self, path, **kwargs):
        url = f"{self.base_url}{path}"
        logger.info(f"POST request: {url}, data: {json.dumps(kwargs.get('json', kwargs.get('data', '')))[:200]}")
        try:
            response = self.session.post(url, timeout=TIMEOUT, **kwargs)
            logger.info(f"POST response: status={response.status_code}, body={response.text[:200]}")
            return response
        except Exception as e:
            logger.error(f"POST request failed: {e}")
            raise

    def put(self, path, **kwargs):
        url = f"{self.base_url}{path}"
        logger.info(f"PUT request: {url}, data: {json.dumps(kwargs.get('json', kwargs.get('data', '')))[:200]}")
        try:
            response = self.session.put(url, timeout=TIMEOUT, **kwargs)
            logger.info(f"PUT response: status={response.status_code}, body={response.text[:200]}")
            return response
        except Exception as e:
            logger.error(f"PUT request failed: {e}")
            raise

    def delete(self, path, **kwargs):
        url = f"{self.base_url}{path}"
        logger.info(f"DELETE request: {url}, params: {kwargs.get('params', '')}")
        try:
            response = self.session.delete(url, timeout=TIMEOUT, **kwargs)
            logger.info(f"DELETE response: status={response.status_code}, body={response.text[:200]}")
            return response
        except Exception as e:
            logger.error(f"DELETE request failed: {e}")
            raise