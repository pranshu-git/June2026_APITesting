import random

from playwright.sync_api import APIRequestContext
import json

import pytest

filepath = "/Users/pranshuyadav/Playwright_API/data_global.json"

@pytest.mark.order(7)
def test_create_new_account(before_each_test: APIRequestContext):
    with open(filepath, "r") as file:
        data = json.load(file)
    payload = {
        "clientName": "John",
        "clientEmail": f"john.doe{random.randint(1000, 9999)}@example.com"
    }
    response = before_each_test.post(f"/api-clients", data=payload)

    assert response.status ==201

    print(json.dumps(response.json(), indent =4))

    data["token"] = response.json()['accessToken']
    with open(filepath, "w") as file:
        json.dump(data, file, indent=4)