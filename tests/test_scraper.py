import pytest
from scraper import scraper_products

def test_scraper_returns_list():
    products = scraper_products()
    assert isinstance(products, list), 

def test_scraper_returns_dicts():
    products = scraper_products()
    if products:
        assert isinstance(products[0], dict),
        assert "price" in products[0],
        assert "name" in products[0],