
from web_info_extractor import main
from web_info_extractor.extractor import (
    ExtractionResult,
    WebFetchError,
)


def test_main_success(monkeypatch, capsys):
    monkeypatch.setattr(
        "builtins.input",
        lambda _: "https://example.com/",
    )

    class FakeExtractor:
        def extract(self, url):
            assert url == "https://example.com/"
            return ExtractionResult(
                title="Example Page",
                links=["https://example.com/docs"],
            )

    monkeypatch.setattr(
        "web_info_extractor.WebInfoExtractor",
        FakeExtractor,
    )

    main()

    output = capsys.readouterr().out

    assert "Title: Example Page" in output
    assert "Links: 1" in output
    assert "- https://example.com/docs" in output


def test_main_empty_url(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: " ")

    main()

    output = capsys.readouterr().out

    assert "Error: URL cannot be empty." in output


def test_main_fetch_error(monkeypatch, capsys):
    monkeypatch.setattr(
        "builtins.input",
        lambda _: "https://example.com/",
    )

    class FakeExtractor:
        def extract(self, url):
            raise WebFetchError("Network error")

    monkeypatch.setattr(
        "web_info_extractor.WebInfoExtractor",
        FakeExtractor,
    )

    main()

    output = capsys.readouterr().out

    assert "Error: Network error" in output
