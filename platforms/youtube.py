from . import BasePlatform


class YouTube(BasePlatform):
    @property
    def name(self) -> str:
        return "YouTube"

    @property
    def color(self) -> str:
        return "91"  # red

    def profile_url(self, username: str) -> str:
        return f"https://www.youtube.com/@{username}"
