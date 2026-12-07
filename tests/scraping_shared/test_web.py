from bs4 import BeautifulSoup

from scraping_shared import web


def test_get_html_parser_returns_beautifulsoup():
    parser = web.getHtmlParser("<html><body><p>hi</p></body></html>")
    assert isinstance(parser, BeautifulSoup)
    assert parser.select_one("p").get_text() == "hi"


def test_create_html_parser_from_url_uses_get_html(monkeypatch):
    monkeypatch.setattr(web, "getHtml", lambda url: f"<div>{url}</div>")

    parser = web.createHtmlParserFromUrl("https://example.com/x")

    assert parser.select_one("div").get_text() == "https://example.com/x"
