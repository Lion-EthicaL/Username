from . import BasePlatform


class Instagram(BasePlatform):
    @property
    def name(self) -> str:
        return "Instagram"

    @property
    def color(self) -> str:
        return "95"  # magenta/pink

    def profile_url(self, username: str) -> str:
        return f"https://www.instagram.com/{username}/"
