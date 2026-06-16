from . import BasePlatform


class WhatsApp(BasePlatform):
    @property
    def name(self) -> str:
        return "WhatsApp"

    @property
    def color(self) -> str:
        return "92"  # green

    def profile_url(self, username: str) -> str:
        return f"https://wa.me/{username}"

    def check(self, username: str) -> dict:
        url = self.profile_url(username)
        return {
            "platform": self.name,
            "username": username,
            "found": False,
            "profile_url": url,
            "status_code": None,
            "error": "WhatsApp does not expose public profiles by username.",
        }
