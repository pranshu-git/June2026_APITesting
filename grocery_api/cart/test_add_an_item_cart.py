import json

from playwright.sync_api import APIRequestContext
import pytest

filepath = "/Users/pranshuyadav/Playwright_API/data_global.json"


@pytest.mark.order(5)
@pytest.mark.dependency(scope="session", name="add_item", depends=["create_cart"])
@pytest.mark.parametrize("pid", [1225, 1709, 1710, 2177])
def test_products(before_each_test: APIRequestContext, pid):
    # Read fresh file to pick up cart_id written by create_cart
    with open(filepath, "r") as file:
        data = json.load(file)

    payload = {"productId": pid, "quantity": 1}
    response = before_each_test.post(
        f"/carts/{data['cart_id']}/items",
        data=json.dumps(payload),
        headers={"Content-Type": "application/json"},
    )
    assert response.status == 201
    print(json.dumps(response.json(), indent=4))

    data["item_id"] = response.json()["itemId"]

    with open(filepath, "w") as file:
        json.dump(data, file, indent=4)

    # response.dispose()
