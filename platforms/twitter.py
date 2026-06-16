from . import BasePlatform


class Twitter(BasePlatform):
    @property
    def name(self) -> str:
        return "Twitter / X"

    @property
    def color(self) -> str:
        return "30"  # black (appears white on dark)

    def profile_url(self, username: str) -> str:
        return f"https://twitter.com/{username}"
