from . import BasePlatform


class Facebook(BasePlatform):
    @property
    def name(self) -> str:
        return "Facebook"

    @property
    def color(self) -> str:
        return "94"  # blue

    def profile_url(self, username: str) -> str:
        return f"https://www.facebook.com/{username}"
