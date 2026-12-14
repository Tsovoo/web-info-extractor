
from .extractor import WebFetchError, WebInfoExtractor


def main() -> None:
    """Run the web information extractor from the command line."""
    url = input("Enter webpage URL: ").strip()

    if not url:
        print("Error: URL cannot be empty.")
        return

    try:
        result = WebInfoExtractor().extract(url)
    except WebFetchError as exc:
        print(f"Error: {exc}")
        return

    print(f"Title: {result.title}")
    print(f"Links: {result.link_count}")

    for link in result.links:
        print(f"- {link}")
