from dataclasses import dataclass
import os
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    app_env: str
    db_path: Path


def get_settings() -> Settings:
    return Settings(
        app_env=os.getenv("APP_ENV", "local"),
        db_path=Path(os.getenv("APP_DB_PATH", "/tmp/afterquery_demo.sqlite3")),
    )
