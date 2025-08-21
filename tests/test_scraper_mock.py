import pytest
from unittest.mock import patch, Mock
from scraper import scraper_products

FAKE_HTML = """
<html>
<body>
<article class="relative isolate sf-search-ad card card--cardShadow s-bg">
    <a class="sf-search-ad-link s-text! hover:no-underline" href="https://dba.dk/annonce/123">Disc Golf Kurv</a>
    <div class="flex justify-between sm:mt-8 text-m space-x-12 font-bold whitespace-nowrap">1.200 kr.</div>
    <span class="whitespace-nowrap">Aarhus</span>
    <span class="whitespace-nowrap">1. juli 2025</span>
    <img src="https://dba.dk/images/kurv.jpg" />
</article>
</body>
</html>
"""

@patch("scraper.requests.get")
def test_scraper_products_with_mock(mock_get):
    mock_response = Mock()
    mock_response.text = FAKE_HTML
    mock_get.return_value = mock_response

    products = scraper_products(ignore_date_filter=True)

    assert len(products) == 1

    product = products[0]
    assert product["name"] == "Disc Golf Kurv"
    assert product["price"] == 1200
    assert product["place"] == "Aarhus"
    assert "1. juli 2025" in product["date"]
    assert product["image"] == "https://dba.dk/images/kurv.jpg"

