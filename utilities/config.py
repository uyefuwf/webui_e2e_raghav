
import os


class Config:

    BASE_URL = os.getenv("url", "https://192.168.1.7/")
    USERNAME = os.getenv("User")
    PASSWORD = os.getenv("pwd")

    @classmethod
    def validate(cls):
        missing = []

        if not cls.USERNAME:
            missing.append("User")

        if not cls.PASSWORD:
            missing.append("pwd")

        if missing:
            raise RuntimeError(
                f"Missing environment variables: {', '.join(missing)}"
            )
