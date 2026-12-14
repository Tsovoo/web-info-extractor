
from web_info_extractor.parser import parse_html


def test_extract_title_and_unique_links():
    html = """
    <html>
        <head><title>Example Page</title></head>
        <body>
            <a href="/docs">Documentation</a>
            <a href="https://example.com/about">About</a>
            <a href="/docs">Documentation</a>
        </body>
    </html>
    """

    title, links = parse_html(html, "https://example.com/")

    assert title == "Example Page"
    assert links == [
        "https://example.com/docs",
        "https://example.com/about",
    ]
    assert len(links) == 2


def test_missing_title_returns_empty_string():
    html = "<html><body></body></html>"

    title, links = parse_html(html, "https://example.com/")

    assert title == ""
    assert links == []


def test_ignores_invalid_and_empty_links():
    html = """
    <html>
        <head><title>Links</title></head>
        <body>
            <a href="">Empty</a>
            <a href="mailto:test@example.com">Email</a>
            <a href="javascript:void(0)">Script</a>
            <a href="ftp://example.com/file">FTP</a>
            <a href="http:///missing-host">Invalid</a>
        </body>
    </html>
    """

    title, links = parse_html(html, "https://example.com/")

    assert title == "Links"
    assert links == []
