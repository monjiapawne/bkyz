import logging
from dataclasses import dataclass, field
from enum import StrEnum, auto
from functools import wraps

import requests

logger = logging.getLogger("svc")


class FetchStatus(StrEnum):
    """Outcome of an external fetch."""

    unreachable = auto()
    timeout = auto()
    not_found = auto()
    http_error = auto()
    invalid_format = auto()
    unknown = auto()
    ok = auto()


def fetch_result(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        status = FetchStatus.ok
        res = {}

        try:
            res = func(*args, **kwargs)
        except requests.exceptions.ConnectionError:
            status = FetchStatus.unreachable
        except requests.exceptions.Timeout:
            status = FetchStatus.timeout
        except (requests.exceptions.JSONDecodeError, KeyError, IndexError):
            status = FetchStatus.invalid_format
        except FetchError as e:
            status = e.status

        res = FetchResult(status, res)

        if not res.ok:
            logger.warning(f"{func.__qualname__} -> {res.status}")

        return res

    return wrapper


class FetchError(Exception):
    status = FetchStatus.unknown


class NotFoundError(FetchError):
    status = FetchStatus.not_found


@dataclass
class FetchResult:
    """Helper for external fetches to"""

    status: FetchStatus
    dict_: dict = field(default_factory=dict)

    @property
    def ok(self) -> bool:
        return self.status == FetchStatus.ok
