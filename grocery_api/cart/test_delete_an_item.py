import json

from playwright.sync_api import APIRequestContext
import pytest

filepath = "/Users/pranshuyadav/Playwright_API/data_global.json"


@pytest.mark.order(6)
@pytest.mark.dependency(scope="session",depends=["add_item"])
def test_delete_an_item(before_each_test: APIRequestContext):
    with open(filepath, "r") as file:
        data = json.load(file)
    response = before_each_test.delete(f"/carts/{data['cart_id']}/items/{data['item_id']}")
    assert response.status == 204

    print(response)