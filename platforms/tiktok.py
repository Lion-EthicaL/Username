from . import BasePlatform


class TikTok(BasePlatform):
    @property
    def name(self) -> str:
        return "TikTok"

    @property
    def color(self) -> str:
        return "31"  # white bg

    def profile_url(self, username: str) -> str:
        return f"https://www.tiktok.com/@{username}"
