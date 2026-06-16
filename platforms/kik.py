from . import BasePlatform


class Kik(BasePlatform):
    @property
    def name(self) -> str:
        return "Kik"

    @property
    def color(self) -> str:
        return "96"  # cyan

    def profile_url(self, username: str) -> str:
        return f"https://kik.me/{username}"
