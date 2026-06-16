import requests
from fake_useragent import UserAgent
import logging
from abc import ABC, abstractmethod

logging.basicConfig(level=logging.CRITICAL)


class BasePlatform(ABC):
    def __init__(self, timeout=15):
        self.timeout = timeout
        self.ua = UserAgent(browsers=["chrome", "firefox", "safari"])
        self.session = requests.Session()
        self.session.headers.update({
            "Accept-Language": "en-US,en;q=0.9",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        })

    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @property
    @abstractmethod
    def color(self) -> str:
        pass

    @abstractmethod
    def profile_url(self, username: str) -> str:
        pass

    def check(self, username: str) -> dict:
        url = self.profile_url(username)
        headers = {"User-Agent": self.ua.random}
        try:
            resp = self.session.get(url, headers=headers, timeout=self.timeout, allow_redirects=True)
            found = resp.status_code == 200
            return {
                "platform": self.name,
                "username": username,
                "found": found,
                "profile_url": url,
                "status_code": resp.status_code,
                "error": None,
            }
        except requests.exceptions.Timeout:
            return {
                "platform": self.name, "username": username,
                "found": False, "profile_url": url,
                "status_code": None, "error": "Timeout",
            }
        except requests.exceptions.ConnectionError:
            return {
                "platform": self.name, "username": username,
                "found": False, "profile_url": url,
                "status_code": None, "error": "Connection refused",
            }
        except Exception as e:
            return {
                "platform": self.name, "username": username,
                "found": False, "profile_url": url,
                "status_code": None, "error": str(e),
            }
