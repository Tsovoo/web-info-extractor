
from dataclasses import dataclass

import requests

from .parser import parse_html


@dataclass(frozen=True)
class ExtractionResult:
    title: str
    links: list[str]

    @property
    def link_count(self) -> int:
        return len(self.links)


class WebFetchError(Exception):
    """Raised when a webpage cannot be fetched."""


class WebInfoExtractor:
    def __init__(self, timeout: float = 10.0) -> None:
        self.timeout = timeout

    def extract(self, url: str) -> ExtractionResult:
        try:
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()
        except requests.RequestException as exc:
            raise WebFetchError(
                f"Could not fetch {url}: {exc}"
            ) from exc

        title, links = parse_html(
            response.text,
            response.url or url,
        )

        return ExtractionResult(title=title, links=links)
