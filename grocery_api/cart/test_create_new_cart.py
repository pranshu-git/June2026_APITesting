import json

from playwright.sync_api import APIRequestContext
import pytest

filepath = "/Users/pranshuyadav/Playwright_API/data_global.json"



@pytest.mark.order(4)
@pytest.mark.dependency(scope="session", name="create_cart")
def test_products(before_each_test: APIRequestContext):
        with open(filepath, "r") as file:
            data = json.load(file)
        response = before_each_test.post(f"/carts")

        # API returns 201 Created for new carts; assert the actual status.
        assert response.status == 201

        print(json.dumps(response.json(), indent =4))

        cart_id = response.json()['cartId']
        data['cart_id'] = cart_id

        with open(filepath, "w") as file:
            json.dump(data, file, indent=4)