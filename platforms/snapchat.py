from . import BasePlatform


class Snapchat(BasePlatform):
    @property
    def name(self) -> str:
        return "Snapchat"

    @property
    def color(self) -> str:
        return "93"  # yellow

    def profile_url(self, username: str) -> str:
        return f"https://www.snapchat.com/add/{username}"
