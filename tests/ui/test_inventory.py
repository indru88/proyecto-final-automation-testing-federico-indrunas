import pytest

pytestmark = [pytest.mark.ui, pytest.mark.regression]


def test_ui_003_catalog_sorts_products_by_ascending_price(inventory):
    products = inventory.product_names()
    original_prices = inventory.prices()
    assert len(products) > 1
    assert len(products) == len(original_prices)

    inventory.sort_low_to_high()

    assert sorted(inventory.product_names()) == sorted(products)
    assert inventory.prices() == sorted(original_prices)
