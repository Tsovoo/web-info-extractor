
from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup


def parse_html(html: str, base_url: str) -> tuple[str, list[str]]:
    """Extract the page title and unique HTTP(S) links from HTML."""
    soup = BeautifulSoup(html, "html.parser")

    title_tag = soup.find("title")
    title = title_tag.get_text(" ", strip=True) if title_tag else ""

    links: list[str] = []
    seen: set[str] = set()

    for anchor in soup.find_all("a", href=True):
        href = anchor.get("href", "").strip()

        if not href:
            continue

        absolute_url = urljoin(base_url, href)
        parsed = urlparse(absolute_url)

        if parsed.scheme in {"http", "https"} and parsed.netloc:
            if absolute_url not in seen:
                seen.add(absolute_url)
                links.append(absolute_url)

    return title, links
