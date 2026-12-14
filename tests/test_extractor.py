
import requests
import pytest
from unittest.mock import Mock, patch

from web_info_extractor.extractor import (
    WebFetchError,
    WebInfoExtractor,
)


def test_successful_extraction():
    html = """
    <html>
        <head><title>Test Website</title></head>
        <body>
            <a href="/about">About</a>
            <a href="/contact">Contact</a>
        </body>
    </html>
    """

    response = Mock()
    response.text = html
    response.url = "https://example.com/"

    with patch(
        "web_info_extractor.extractor.requests.get",
        return_value=response,
    ) as mock_get:
        result = WebInfoExtractor(timeout=5).extract(
            "https://example.com/"
        )

    assert result.title == "Test Website"
    assert result.links == [
        "https://example.com/about",
        "https://example.com/contact",
    ]
    assert result.link_count == 2

    mock_get.assert_called_once_with(
        "https://example.com/",
        timeout=5,
    )
    response.raise_for_status.assert_called_once()


def test_empty_response_url_uses_input_url():
    response = Mock()
    response.text = '<a href="docs">Docs</a>'
    response.url = ""

    with patch(
        "web_info_extractor.extractor.requests.get",
        return_value=response,
    ):
        result = WebInfoExtractor().extract(
            "https://example.com/base/"
        )

    assert result.links == [
        "https://example.com/base/docs"
    ]


def test_connection_error():
    with patch(
        "web_info_extractor.extractor.requests.get",
        side_effect=requests.ConnectionError("Network error"),
    ):
        with pytest.raises(WebFetchError, match="Could not fetch"):
            WebInfoExtractor().extract("https://example.com/")


def test_http_error():
    response = Mock()
    response.raise_for_status.side_effect = requests.HTTPError(
        "404 Not Found"
    )

    with patch(
        "web_info_extractor.extractor.requests.get",
        return_value=response,
    ):
        with pytest.raises(WebFetchError):
            WebInfoExtractor().extract("https://example.com/")
