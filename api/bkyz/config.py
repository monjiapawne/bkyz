import os


class ConfigError(RuntimeError):
    pass


def _str_to_bool(value: str | None) -> bool:
    return value is not None and value.strip().lower() in ("true", "1")


def _required(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise ConfigError(f"{name} must be set")
    return value


class Config:
    # Read from env
    SECRET_KEY = os.getenv("SECRET_KEY", "please_change_me_only_for_dev")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///bkyz.db")
    COVERS_DIR = os.getenv("COVERS_DIR")
    TIMEZONE = os.getenv("TIMEZONE", "UTC")
    GIT_COMMIT = os.getenv("GIT_COMMIT", "unknown")

    # Defaults testing/prod overide some
    ENABLE_DOCS = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = False


class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = os.getenv("TEST_DATABASE_URL", "sqlite://")


class ProdConfig(Config):
    ENABLE_DOCS = _str_to_bool(os.getenv("ENABLE_DOCS", "false"))
    SESSION_COOKIE_SECURE = True

    @property
    def SECRET_KEY(self):
        key = _required("SECRET_KEY")
        if key.startswith("please_change_me"):
            raise ConfigError("SECRET_KEY must not be the dev placeholder")
        return key

    @property
    def SQLALCHEMY_DATABASE_URI(self):
        return _required("DATABASE_URL")
